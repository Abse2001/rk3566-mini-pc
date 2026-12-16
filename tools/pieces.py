"""Core nets that fell into more than one piece when the board-to-board connectors were removed (their traces
met only on a connector pad). Writes work/core-pieces.json: {net: [[(layer or None, x, y), ...] per piece]}.
Usage: python3 tools/pieces.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import check

ROOT = Path(__file__).resolve().parents[1]
G = check.fast_items(core_only=True)
_, split = check.check(G, verbose=False)
out = {}
for net, parts in split.items():
    ps = []
    for p in parts:
        pts = []
        for i in p:
            if i["kind"] == "trace":
                pts += [(i["layers"][0], x, y) for x, y in i["pts"]]
            elif i["kind"] in ("via", "hole_pad"):
                pts.append((None, i["x"], i["y"]))
            elif i["kind"] == "pad":
                pts.append((i["layers"][0], i["x"], i["y"]))
        if pts:
            ps.append(pts)
    if len(ps) > 1:
        out[net] = sorted(ps, key=len, reverse=True)
(ROOT / "work/core-pieces.json").write_text(json.dumps(out))
for net, ps in sorted(out.items()):
    print(net, [len(p) for p in ps], [tuple(round(v, 2) if isinstance(v, float) else v for v in p[0]) for p in ps[1:]])
