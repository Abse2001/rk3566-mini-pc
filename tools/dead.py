"""Dead-end copper left behind by the removed CM4 connector J1: core traces of nets that no new part uses, with an
end that touches nothing (it used to end on a connector pad), and whatever hangs only on those.
Lists them (published trace numbers) and writes work/dead-stubs.json; the ones actually left out are named in
design/core-removals.json. Usage: python3 tools/dead.py"""
import json
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon
from shapely.strtree import STRtree

sys.path.insert(0, str(Path(__file__).parent))
import geom

ROOT = Path(__file__).resolve().parents[1]
X_MAX = -14.0     # only stubs that reach into the strip where the connector sat
core = json.loads((ROOT / "work/core-pristine.json").read_text())   # the published core, nothing left out
G = geom.load(str(ROOT / "work/parts.circuit.json"))
new = set(json.loads((ROOT / "design/new-refs.json").read_text()))
used = {i["net"] for i in G["items"] if i.get("ref") in new and i.get("net")}

things = []     # dict(kind, net, layers, shape, idx)
for i, t in enumerate(core["traces"]):
    r = t["route"]
    things.append(dict(kind="trace", net=t["net"], layers={r[0]["layer"]}, shape=LineString([(p["x"], p["y"]) for p in r]).buffer(r[0]["width"] / 2), idx=i,
                       ends=[(r[0]["x"], r[0]["y"]), (r[-1]["x"], r[-1]["y"])], w=r[0]["width"]))
ALL = {"top", "inner1", "inner2", "inner3", "inner4", "bottom"}
for v in core["vias"] + core["footprintVias"]:
    things.append(dict(kind="via", net=v["net"], layers=ALL, shape=Point(v["x"], v["y"]).buffer(v["d"] / 2)))
for p in core["pours"]:
    things.append(dict(kind="pour", net=p["net"], layers={p["layer"]}, shape=Polygon(p["outer"], p["holes"]).buffer(0)))
for it in G["items"]:
    if it["kind"] in ("pad", "hole_pad") and it.get("net"):
        things.append(dict(kind="pad", net=it["net"], layers=set(it["layers"]) if it["kind"] == "pad" else ALL, shape=it["shape"]))

by_net = {}
for t in things:
    by_net.setdefault(t["net"], []).append(t)
dead = []
for net, items in by_net.items():
    if net in used or net == "GND":
        continue
    tree = STRtree([t["shape"] for t in items])
    nb = {k: set() for k in range(len(items))}
    for a, t in enumerate(items):
        for b in tree.query(t["shape"]):
            if a != b and t["layers"] & items[b]["layers"] and t["shape"].intersects(items[b]["shape"]):
                nb[a].add(int(b))
    alive = set(range(len(items)))
    changed = True
    while changed:
        changed = False
        for a in sorted(alive):
            t = items[a]
            live = nb[a] & alive
            if t["kind"] == "trace":
                # each end must touch something else that is still there
                ok = all(any(items[b]["layers"] & t["layers"] and items[b]["shape"].intersects(Point(e).buffer(t["w"] / 2)) for b in live) for e in t["ends"])
            elif t["kind"] == "via":
                ok = len(live) >= 2 or any(items[b]["kind"] in ("pad", "pour") for b in live)
            else:
                ok = True
            if not ok:
                alive.discard(a)
                changed = True
    for a, t in enumerate(items):
        if a not in alive and t["kind"] == "trace" and any(p["x"] < X_MAX for p in core["traces"][t["idx"]]["route"]):
            dead.append(t["idx"])
dead.sort()
(ROOT / "work/dead-stubs.json").write_text(json.dumps(dict(traces=dead)))
for i in dead:
    r = core["traces"][i]["route"]
    print(i, core["traces"][i]["net"], r[0]["layer"], f'{LineString([(p["x"], p["y"]) for p in r]).length:.1f} mm', (round(r[0]["x"], 1), round(r[0]["y"], 1)), (round(r[-1]["x"], 1), round(r[-1]["y"], 1)))
