"""Draws the board with the copper added so far: python3 tools/show.py out.png x0,y0,x1,y1 [layers] [dpi]
Core copper is drawn pale, added copper (ext/*.json) solid, pads with their part names."""
import json
import pickle
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import LineString, Point

sys.path.insert(0, str(Path(__file__).parent))
import geom
import plot

ROOT = Path(__file__).resolve().parents[1]


def show(out, win, layers=("top", "inner3", "bottom"), dpi=110, nets=False):
    core = json.loads((ROOT / "core/core.json").read_text())
    G = geom.load(str(ROOT / "work/parts.circuit.json"))
    x0, y0, x1, y1 = win
    ext = dict(traces=[], vias=[])
    drop = set()
    drop_v = set()
    for f in sorted((ROOT / "ext").glob("*.json")):
        if f.name == "copper.json":
            continue
        e = json.loads(f.read_text())
        ext["traces"] += e.get("traces", [])
        ext["vias"] += e.get("vias", [])
        drop |= set(e.get("drop_traces", []))
        drop_v.update((round(x, 4), round(y, 4)) for x, y in e.get("drop_vias", []))
        ext["traces"] += e.get("kept", [])

    def extra(ax):
        for i, t in enumerate(core.get("traces", [])):
            if i in drop:
                continue
            r = t["route"]
            if r[0]["layer"] in layers and any(x0 < p["x"] < x1 and y0 < p["y"] < y1 for p in r):
                for q in plot.patch(LineString([(p["x"], p["y"]) for p in r]).buffer(r[0]["width"] / 2), fc=plot.COL[r[0]["layer"]], ec="none", alpha=0.3):
                    ax.add_patch(q)
        for v in core.get("vias", []) + core["footprintVias"]:
            if x0 < v["x"] < x1 and y0 < v["y"] < y1 and (round(v["x"], 4), round(v["y"], 4)) not in drop_v:
                for q in plot.patch(Point(v["x"], v["y"]).buffer(v["d"] / 2).difference(Point(v["x"], v["y"]).buffer(v["hole"] / 2)), fc="#999999", ec="none"):
                    ax.add_patch(q)
        for t in ext["traces"]:
            r = t["route"]
            if r[0]["layer"] in layers and any(x0 < p["x"] < x1 and y0 < p["y"] < y1 for p in r):
                for q in plot.patch(LineString([(p["x"], p["y"]) for p in r]).buffer(r[0]["width"] / 2), fc=plot.COL[r[0]["layer"]], ec="none", alpha=0.9):
                    ax.add_patch(q)
                if nets:
                    m = r[len(r) // 2]
                    ax.text(m["x"], m["y"], t["net"][-9:], fontsize=3.5, color="k")
        for v in ext["vias"]:
            if x0 < v["x"] < x1 and y0 < v["y"] < y1:
                for q in plot.patch(Point(v["x"], v["y"]).buffer(v["d"] / 2).difference(Point(v["x"], v["y"]).buffer(v["hole"] / 2)), fc="k", ec="none"):
                    ax.add_patch(q)
    plot.draw(out, win, layers, G, labels="refs", dpi=dpi, extra=extra)


if __name__ == "__main__":
    a = sys.argv[1:]
    show(a[0], tuple(float(v) for v in a[1].split(",")), tuple(a[2].split(",")) if len(a) > 2 else ("top", "inner3", "bottom"), int(a[3]) if len(a) > 3 else 110)
