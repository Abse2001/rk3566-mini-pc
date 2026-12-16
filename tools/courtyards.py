"""Lists courtyard overlaps that involve a new part: python3 tools/courtyards.py [circuit.json]"""
import json
import sys
from pathlib import Path
from shapely import affinity
from shapely.geometry import Polygon, box

ROOT = Path(__file__).resolve().parents[1]


def courtyards(data):
    src = {e["source_component_id"]: e["name"] for e in data if e["type"] == "source_component"}
    comp = {e["pcb_component_id"]: e for e in data if e["type"] == "pcb_component"}
    out = {}
    for e in data:
        if e["type"] == "pcb_courtyard_rect":
            g = box(e["center"]["x"] - e["width"] / 2, e["center"]["y"] - e["height"] / 2, e["center"]["x"] + e["width"] / 2, e["center"]["y"] + e["height"] / 2)
            if e.get("ccw_rotation"):
                g = affinity.rotate(g, e["ccw_rotation"], origin=(e["center"]["x"], e["center"]["y"]))
        elif e["type"] == "pcb_courtyard_outline":
            g = Polygon([(p["x"], p["y"]) for p in e["outline"]]).buffer(0)
        else:
            continue
        c = comp.get(e.get("pcb_component_id"))
        if c:
            out[src[c["source_component_id"]]] = (e.get("layer", c["layer"]), g)
    return out


if __name__ == "__main__":
    data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else ROOT / "work/parts.circuit.json"))
    new = set(json.loads((ROOT / "design/new-refs.json").read_text()))
    cy = courtyards(data)
    refs = sorted(cy)
    n = 0
    for i, a in enumerate(refs):
        for b in refs[i + 1:]:
            if not ({a, b} & new) or cy[a][0] != cy[b][0]:
                continue
            ov = cy[a][1].intersection(cy[b][1])
            if ov.area > 1e-6:
                x0, y0, x1, y1 = ov.bounds
                n += 1
                print(f"{a:5} {b:5} {cy[a][0]:6} overlap {x1 - x0:.2f} x {y1 - y0:.2f}   {a} {tuple(round(v, 2) for v in cy[a][1].bounds)}  {b} {tuple(round(v, 2) for v in cy[b][1].bounds)}")
    print(n, "overlaps")
