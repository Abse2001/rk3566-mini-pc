"""Exact-geometry checks of the board: python3 tools/check.py [index.circuit.json | --fast]

  clearance     copper of different nets on a layer            >= 0.09 mm (JLCPCB), new copper is routed at 0.127
  hole          drilled hole edge to copper of another net     >= 0.20 mm (JLCPCB via-hole rule)
  npth          unplated hole edge to copper                   >= 0.25 mm
  drill         hole edge to hole edge                         >= 0.20 mm
  edge          copper to the board edge                       >= 0.20 mm (edge connectors' own pads excepted)
  connectivity  every net is one piece and reaches all its pads; no two nets touch

--fast checks the data before a full build: pads from work/parts.circuit.json, copper from core/ and ext/.
A violation is listed as "new" when at least one of the two items was added for the mini PC."""
import collections
import json
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, box
from shapely.strtree import STRtree

sys.path.insert(0, str(Path(__file__).parent))
import geom

ROOT = Path(__file__).resolve().parents[1]
LAYERS = geom.LAYERS
MIN_CLEAR, MIN_HOLE, MIN_NPTH, MIN_DRILL, MIN_EDGE = 0.09, 0.20, 0.25, 0.20, 0.20
EPS = 1e-6


def fast_items(core_only=False):
    """The board assembled from the data files (no tscircuit build needed)."""
    G = geom.load(str(ROOT / "work/parts.circuit.json"))
    core = json.loads((ROOT / "core/core.json").read_text())
    eco = set(json.loads((ROOT / "design/eco-placement.json").read_text()))
    new = set(json.loads((ROOT / "design/new-refs.json").read_text())) - eco
    items = [dict(i, new=i.get("ref") in new) for i in G["items"] if i["kind"] in ("pad", "hole_pad") and not (core_only and i.get("ref") in new)]
    ext = dict(traces=[], vias=[], pours=[])
    drop, drop_p, drop_v = set(), set(), set()
    for f in sorted((ROOT / "ext").glob("*.json")):
        if f.name == "copper.json" or core_only:
            continue
        e = json.loads(f.read_text())
        for k in ext:
            ext[k] += e.get(k, [])
        ext["traces"] += e.get("kept", [])
        drop |= set(e.get("drop_traces", []))
        drop_p |= set(e.get("drop_pours", []))
        drop_v |= {(round(x, 4), round(y, 4)) for x, y in e.get("drop_vias", [])}

    def add_traces(ts, new):
        for i, t in enumerate(ts):
            if not new and i in drop:
                continue
            run = []
            for p in t["route"]:
                if run and run[-1]["layer"] != p["layer"]:
                    _emit(items, run, t["net"], new)
                    run = []
                run.append(p)
            _emit(items, run, t["net"], new)

    def add_vias(vs, new):
        for v in vs:
            c = Point(v["x"], v["y"])
            items.append(dict(kind="via", net=v["net"], layers=list(LAYERS), shape=c.buffer(v["d"] / 2, 24), hole=c.buffer(v["hole"] / 2, 24), x=v["x"], y=v["y"], new=new))

    def add_pours(ps, new):
        for p in ps:
            items.append(dict(kind="pour", net=p["net"], layers=[p["layer"]], shape=Polygon(p["outer"], p["holes"]).buffer(0), new=new))

    add_traces(core["traces"], False)
    add_vias([v for v in core["vias"] + core["footprintVias"] if (round(v["x"], 4), round(v["y"], 4)) not in drop_v], False)
    add_pours([p for i, p in enumerate(core["pours"]) if i not in drop_p], False)
    add_traces(ext["traces"], True)
    add_vias(ext["vias"], True)
    add_pours(ext["pours"], True)
    return dict(board=G["board"], items=items, holes=G["holes"])


def _emit(items, run, net, new):
    if len(run) < 2:
        return
    pts = [(p["x"], p["y"]) for p in run]
    w = run[0]["width"]
    g = LineString(pts).buffer(w / 2, 8) if len(set(pts)) > 1 else Point(pts[0]).buffer(w / 2, 8)
    items.append(dict(kind="trace", net=net, layers=[run[0]["layer"]], shape=g, w=w, new=new, x=pts[0][0], y=pts[0][1], pts=pts))


def where(a):
    c = a["shape"].representative_point()
    return f"{a['kind']}{'/' + a['ref'] if a.get('ref') else ''} {a.get('net')} ({c.x:.2f},{c.y:.2f})"


def check(G, verbose=True):
    items, b = G["items"], G["board"]
    out = collections.defaultdict(list)
    board = box(b["x0"], b["y0"], b["x1"], b["y1"])
    by_layer = {l: [i for i in items if l in i["layers"]] for l in LAYERS}
    # ---- clearance and shorts, per layer ----
    touching = collections.defaultdict(set)   # connectivity graph over item indices
    idx = {id(i): k for k, i in enumerate(items)}
    for l in LAYERS:
        its = by_layer[l]
        tree = STRtree([i["shape"] for i in its])
        for k, a in enumerate(its):
            for m in tree.query(a["shape"].buffer(0.25)):
                if m <= k:
                    continue
                c = its[m]
                if a["net"] and a["net"] == c["net"]:
                    if a["shape"].intersects(c["shape"]):
                        touching[idx[id(a)]].add(idx[id(c)])
                        touching[idx[id(c)]].add(idx[id(a)])
                    continue
                d = a["shape"].distance(c["shape"])
                if d < MIN_CLEAR - EPS:
                    out["short" if d < EPS else "clearance"].append((d, l, a, c))
    # ---- holes ----
    holes = [i for i in items if i["kind"] in ("via", "hole_pad")]
    npth = G["holes"]
    for l in LAYERS:
        its = by_layer[l]
        tree = STRtree([i["shape"] for i in its])
        for h in holes:
            for m in tree.query(h["hole"].buffer(MIN_HOLE + 0.05)):
                c = its[m]
                if c is h or (c["net"] and c["net"] == h["net"]):
                    continue
                d = h["hole"].distance(c["shape"])
                if d < MIN_HOLE - EPS:
                    out["hole"].append((d, l, h, c))
        for h in npth:
            for m in tree.query(h["shape"].buffer(MIN_NPTH + 0.05)):
                c = its[m]
                d = h["shape"].distance(c["shape"])
                if d < MIN_NPTH - EPS:
                    out["npth"].append((d, l, dict(kind="npth", net=None, shape=h["shape"], new=True), c))
    drills = [dict(kind=h["kind"], net=h["net"], shape=h["hole"], new=h.get("new", False), ref=h.get("ref")) for h in holes] + [dict(kind="npth", net=None, shape=h["shape"], new=True) for h in npth]
    tree = STRtree([d["shape"] for d in drills])
    for k, a in enumerate(drills):
        for m in tree.query(a["shape"].buffer(MIN_DRILL + 0.05)):
            if m > k:
                d = a["shape"].distance(drills[m]["shape"])
                if d < MIN_DRILL - EPS:
                    out["drill"].append((d, "all", a, drills[m]))
    # ---- edge ----
    inner = board.buffer(-MIN_EDGE)
    for i in items:
        if not inner.contains(i["shape"]) and i["kind"] not in ("pad", "hole_pad"):
            out["edge"].append((board.exterior.distance(i["shape"]), i["layers"][0], i, i))
    # ---- connectivity ----
    parent = list(range(len(items)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, bs in touching.items():
        for c in bs:
            parent[find(a)] = find(c)
    groups = collections.defaultdict(lambda: collections.defaultdict(list))
    for k, i in enumerate(items):
        if i["net"]:
            groups[i["net"]][find(k)].append(i)
    split = {}
    for net, g in groups.items():
        parts = [v for v in g.values()]
        if len(parts) > 1:
            with_pads = [p for p in parts if any(i["kind"] in ("pad", "hole_pad") for i in p)]
            loose = [p for p in parts if p not in with_pads and any(i.get("new") for i in p)]   # new copper joined to nothing
            if len(with_pads) > 1 or (loose and len(parts) > 1):
                split[net] = with_pads + loose if with_pads else loose
    if verbose:
        for kind in ("short", "clearance", "hole", "npth", "drill", "edge"):
            v = out[kind]
            new = [x for x in v if x[2].get("new") or x[3].get("new")]
            print(f"{kind:12} {len(v):4} total, {len(new):4} involving new copper" + (f", worst {min(x[0] for x in v):.3f} mm" if v else ""))
            for d, l, a, c in sorted(new, key=lambda x: x[0])[:12]:
                print(f"    {d:.3f} mm on {l}: {where(a)} <-> {where(c)}")
        print(f"connectivity {len(split):4} nets in more than one piece")
        for net, parts in sorted(split.items()):
            parts = sorted(parts, key=len, reverse=True)
            small = "; ".join(where(p[0]) + (" +" + ",".join(sorted({i["ref"] for i in p if i.get("ref")})[:4]) if any(i.get("ref") for i in p) else "") for p in parts[1:6])
            print(f"    {net}: {len(parts)} pieces; apart from the main one: {small}")
    return out, split


if __name__ == "__main__":
    a = sys.argv[1:]
    G = fast_items() if "--fast" in a else None
    if G is None:
        G = geom.load(a[0] if a else str(ROOT / "index.circuit.json"))
        # the built file does not say which net a hand-placed via is on: take it from the data the board is built from
        at = {}
        for f in ("core/core.json", "ext/copper.json"):
            d = json.loads((ROOT / f).read_text())
            for v in d["vias"] + d.get("footprintVias", []):
                at[(round(v["x"], 4), round(v["y"], 4))] = v.get("net")
        for i in G["items"]:
            if i["kind"] == "via" and i["net"] is None:
                i["net"] = at.get((round(i["x"], 4), round(i["y"], 4)))
    check(G)
