"""Planes for the new parts of the board, and the final copper file.

Ground continues on inner1 and inner4 over both new zones (overlapping the core's planes along its old edge), the
right zone's inner2 is split between 5 V and the auxiliary 3.3 V, and a 5 V fill on the bottom joins the USB-C
supply to the core's 5 V trunk. Each plane is its region minus a gap around everything of another net.
Reads ext/right.json and ext/left.json, writes ext/planes.json and ext/copper.json.
Usage: python3 tools/planes.py"""
import json
import sys
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from shapely.strtree import STRtree

sys.path.insert(0, str(Path(__file__).parent))
import check

ROOT = Path(__file__).resolve().parents[1]
GAP, HOLE_GAP, NPTH_GAP, MIN_AREA = 0.2, 0.3, 0.4, 0.3

out = ROOT / "ext/planes.json"
out.unlink(missing_ok=True)
G = check.fast_items()
b = G["board"]
right = json.loads((ROOT / "ext/right.json").read_text())
left = json.loads((ROOT / "ext/left.json").read_text())
R3 = unary_union([Polygon(p) for p in right["planes"]["R3"]])
R5 = unary_union([Polygon(p) for p in right["planes"]["R5"]])
IN = 0.3   # copper to board edge
zr = box(19.5, b["y0"] + IN, b["x1"] - IN, b["y1"] - IN)
zl = box(b["x0"] + IN, b["y0"] + IN, -19.5, b["y1"] - IN)
bridge = unary_union([Polygon(p) for p in right["planes"]["bridge"]])
SPEC = [("inner1", "GND", zr), ("inner1", "GND", zl), ("inner4", "GND", zr), ("inner4", "GND", zl), ("inner2", "GND", zl),
        ("inner2", "VCC3V3_AUX", R3), ("inner2", "VCC5V0_SYS", R5), ("bottom", "VCC5V0_SYS", bridge)]

items = G["items"]
tree = STRtree([i["shape"] for i in items])
npth = [h["shape"] for h in G["holes"]]
pours, made = [], []
for layer, net, region in SPEC:
    cut = [h.buffer(NPTH_GAP) for h in npth if h.intersects(region)]
    own = []
    for k in tree.query(region.buffer(1.0)):
        i = items[k]
        if layer not in i["layers"]:
            continue
        if i.get("net") == net:
            own.append(i["shape"])
            continue
        cut.append(i["shape"].buffer(GAP))
        if i.get("hole") is not None:
            cut.append(i["hole"].buffer(HOLE_GAP))
    for l2, n2, g2 in made:   # planes made earlier on this layer
        if l2 == layer and n2 != net:
            cut.append(g2.buffer(GAP))
    g = region.difference(unary_union(cut)).buffer(-0.1).buffer(0.1)
    own = unary_union(own) if own else None
    n = 0
    for part in getattr(g, "geoms", [g]):
        if part.area < MIN_AREA or own is None or not part.intersects(own):
            continue   # a sliver, or an island nothing of its net touches
        part = part.simplify(0.005)
        pours.append(dict(net=net, layer=layer, outer=[list(c) for c in part.exterior.coords], holes=[[list(c) for c in r.coords] for r in part.interiors]))
        made.append((layer, net, part))
        n += 1
    print(f"{layer:7s} {net:11s} {n} piece(s), {sum(p.area for l, m, p in made[-n:]) if n else 0:.0f} mm2")

# ---- the core's own planes get clearance holes for new vias that go through them (the reopened strip on the left) ----
core = json.loads((ROOT / "core/core.json").read_text())
new_vias = [v for v in right["vias"] + left["vias"] if abs(v["x"]) < 20.0]
drop_pours, cut_pours = [], {}
for k, p in enumerate(core["pours"]):
    g = Polygon(p["outer"], p["holes"]).buffer(0)
    holes = [Point(v["x"], v["y"]).buffer(max(v["d"] / 2 + GAP, v["hole"] / 2 + HOLE_GAP)) for v in new_vias
             if v["net"] != p["net"] and g.distance(Point(v["x"], v["y"])) < v["d"] / 2 + GAP]
    if not holes:
        continue
    g2 = g.difference(unary_union(holes))
    parts = sorted(getattr(g2, "geoms", [g2]), key=lambda q: -q.area)
    assert all(q.area < MIN_AREA for q in parts[1:]), f"a new via cuts core plane {p['layer']} {p['net']} in two"
    drop_pours.append(k)
    cut_pours[k] = (parts[0], len(holes))

# A small piece of a core plane that the holes leave touching nothing of its net (no other piece of its plane, no via
# or trace of its net that stays) is removed; it would be an island.
gone_v = {(round(x, 4), round(y, 4)) for x, y in left.get("drop_vias", [])}
gone_t = set(left.get("drop_traces", [])) | set(right.get("drop_traces", []))
for k, (part, n_holes) in cut_pours.items():
    p = core["pours"][k]
    if part.area < 1.0:
        others = [cut_pours[j][0] if j in cut_pours else Polygon(q["outer"], q["holes"]).buffer(0)
                  for j, q in enumerate(core["pours"]) if j != k and q["net"] == p["net"] and q["layer"] == p["layer"]]
        vias = [Point(v["x"], v["y"]).buffer(v["d"] / 2) for v in core["vias"] + new_vias
                if v["net"] == p["net"] and (round(v["x"], 4), round(v["y"], 4)) not in gone_v]
        lines = [LineString([(q["x"], q["y"]) for q in t["route"]]).buffer(t["route"][0]["width"] / 2) for i, t in enumerate(core["traces"])
                 if t["net"] == p["net"] and i not in gone_t and t["route"][0]["layer"] == p["layer"] and len(t["route"]) > 1]
        if not any(part.distance(o) < 1e-6 for o in others + vias + lines):
            print(f"core plane {p['layer']} {p['net']}: a {part.area:.2f} mm2 piece left touching nothing of its net by the holes, removed")
            continue
    pours.append(dict(net=p["net"], layer=p["layer"], outer=[list(c) for c in part.exterior.coords], holes=[[list(c) for c in r.coords] for r in part.interiors]))
    print(f"core plane {p['layer']} {p['net']}: {n_holes} clearance hole(s) for new vias")

out.write_text(json.dumps(dict(pours=pours, drop_pours=drop_pours), separators=(",", ":")))
copper = dict(traces=right["traces"] + right.get("kept", []) + left["traces"] + left.get("kept", []), vias=right["vias"] + left["vias"], pours=pours,
              drop_traces=right.get("drop_traces", []) + left.get("drop_traces", []), drop_vias=left.get("drop_vias", []), drop_pours=drop_pours)
(ROOT / "ext/copper.json").write_text(json.dumps(copper, separators=(",", ":")))
print(f"ext/copper.json: {len(copper['traces'])} traces, {len(copper['vias'])} vias, {len(pours)} planes")
