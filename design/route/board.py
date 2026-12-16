"""Loads the board for routing: the frozen core copper, every pad of the placed parts, holes and the board edge."""
import json
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, box

from grid import CLEAR, EDGE_CLEAR, LAYERS, ROOT, SIG, SLACK, W, Window

sys.path.insert(0, str(ROOT / "tools"))
import geom  # noqa: E402

CORE_X = 20.2   # the core's planes end at 19.685; no new via may be drilled inside this


def load(side, cuts=None, drop_vias=(), via_zone=None, slack=None):
    """side: 'right' or 'left'. cuts: {core trace index: [replacement point lists]} for trimmed core traces.
    drop_vias: (x, y) of core vias that are taken out. via_zone: part of the core where new vias are allowed
    (the core's planes get their clearance holes for them in tools/planes.py)."""
    core = json.loads((ROOT / "core/core.json").read_text())
    G = geom.load(str(ROOT / "work/parts.circuit.json"))
    b = G["board"]
    x0, x1 = (14.0, b["x1"]) if side == "right" else (b["x0"], -14.0)
    nets = {t["net"] for t in core["traces"]} | {v["net"] for v in core["vias"]} | {p["net"] for p in core["pours"]} | {i["net"] for i in G["items"] if i.get("net")}
    w = Window(x0, x1, b["y0"], b["y1"], nets)
    if slack is not None:
        w.slack = slack
    win = w.box
    board = box(b["x0"], b["y0"], b["x1"], b["y1"])
    w.claim(win.difference(board.buffer(-(EDGE_CLEAR + W / 2))), SIG, None)
    core_box = box(-CORE_X, b["y0"], CORE_X, b["y1"])
    w.block_via(core_box if via_zone is None else core_box.difference(via_zone))
    gone = {(round(x, 4), round(y, 4)) for x, y in drop_vias}
    w.block_via(win.difference(board.buffer(-0.6)))
    cuts = cuts or {}
    eco = set(json.loads((ROOT / "design/eco-placement.json").read_text()))
    new = set(json.loads((ROOT / "design/new-refs.json").read_text())) - eco   # parts whose pads still need copper
    w.todo = {}
    for i, t in enumerate(core["traces"]):
        if via_zone is not None and i not in cuts and t["route"][0]["layer"] not in SIG:
            ls = LineString([(p["x"], p["y"]) for p in t["route"]])
            if ls.intersects(via_zone):     # copper on the plane layers: a new via must keep clear of it too
                w.block_via(ls.buffer(t["route"][0]["width"] / 2 + 0.2 + 0.2))
        for pts in ([[(p["x"], p["y"], p["layer"], p["width"]) for p in t["route"]]] if i not in cuts else cuts[i]):
            run = []
            for q in pts:
                if run and run[-1][2] != q[2]:
                    _trace(w, t["net"], run, win, i in cuts)
                    run = []
                run.append(q)
            _trace(w, t["net"], run, win, i in cuts)
    for v in core["vias"] + core["footprintVias"]:
        if win.contains(Point(v["x"], v["y"])) and (round(v["x"], 4), round(v["y"], 4)) not in gone:
            w.add_via(v["x"], v["y"], v["d"], v["hole"], v["net"])
            w.seed(v["net"], None, v["x"], v["y"])
    for p in core["pours"]:
        if p["layer"] in SIG:
            g = Polygon(p["outer"], p["holes"]).buffer(0)
            if g.intersects(win):
                w.add_copper(g.intersection(win.buffer(1)), [p["layer"]], p["net"])
    for it in G["items"]:
        if it["kind"] not in ("pad", "hole_pad") or not it["shape"].intersects(win):
            continue
        ls = [l for l in it["layers"] if l in SIG]
        if it.get("net"):
            w.add_copper(it["shape"], ls, it["net"])
            if it.get("ref") in new:
                w.todo.setdefault(it["net"], []).append((None if it["kind"] == "hole_pad" else it["layers"][0], it["x"], it["y"], it["ref"], tuple(it["names"])))
            else:
                w.seed(it["net"], None if it["kind"] == "hole_pad" else it["layers"][0], it["x"], it["y"])
        else:
            w.claim(it["shape"].buffer(CLEAR + W / 2 + SLACK), ls, None)
        if it["kind"] == "hole_pad":
            w.block_via(it["shape"].buffer(0.3))
    for h in G["holes"]:
        if h["shape"].intersects(win):
            w.add_hole(h["shape"])
    w.G = G
    # core nets left in more than one piece by the removal of the connectors (tools/pieces.py)
    pf = ROOT / "work/core-pieces.json"
    w.pieces = {}
    if pf.exists():
        for net, ps in json.loads(pf.read_text()).items():
            ps = [[tuple(q) for q in p if win.contains(Point(q[1], q[2]))] for p in ps]
            if sum(1 for p in ps if p) > 1:
                w.pieces[net] = [p for p in ps if p]
    w.pads = {}
    for it in G["items"]:
        if it["kind"] in ("pad", "hole_pad") and it.get("ref"):
            for n in it["names"]:
                w.pads[(it["ref"], n)] = it
    return w


def _trace(w, net, run, win, cut=False):
    if len(run) < 2:
        return
    ls = LineString([(q[0], q[1]) for q in run])
    if not ls.intersects(win):
        return
    if cut:
        # a trimmed trace: along its length it keeps others away like any trace; round its cut ends only the exact
        # clearance, without the grid's margin, so that lines beside it can still pass close to where it stops
        r = run[0][3] / 2 + CLEAR + W / 2
        w.claim(ls.buffer(r + w.slack, cap_style="flat").union(Point(ls.coords[0]).buffer(r)).union(Point(ls.coords[-1]).buffer(r)),
                [run[0][2]], net)
    else:
        w.add_copper(ls.buffer(run[0][3] / 2), [run[0][2]], net)
    for q in run:
        if win.contains(Point(q[0], q[1])):
            w.seed(net, run[0][2], q[0], q[1])
