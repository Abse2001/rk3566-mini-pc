"""Draws the rendered board (or a window of it) to a PNG: python3 tools/plot.py out.png [x0,y0,x1,y1] [layers] [circuit.json]"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MPath
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import geom

COL = dict(top="#d62728", inner1="#2ca02c", inner2="#ff7f0e", inner3="#9467bd", inner4="#17becf", bottom="#1f77b4")


def patch(g, **kw):
    polys = getattr(g, "geoms", [g])
    out = []
    for p in polys:
        if p.geom_type != "Polygon" or p.is_empty:
            continue
        verts, codes = [], []
        for ring in [p.exterior, *p.interiors]:
            c = np.asarray(ring.coords)
            verts += list(c)
            codes += [MPath.MOVETO] + [MPath.LINETO] * (len(c) - 2) + [MPath.CLOSEPOLY]
        out.append(PathPatch(MPath(verts, codes), **kw))
    return out


def draw(out, win=None, layers=("top", "bottom"), path="index.circuit.json", labels=True, pours=False, dpi=None, extra=None):
    G = geom.load(path) if isinstance(path, str) else path
    b = G["board"]
    x0, y0, x1, y1 = win or (b["x0"] - 1, b["y0"] - 1, b["x1"] + 1, b["y1"] + 1)
    scale = min(24 / (x1 - x0), 16 / (y1 - y0))
    fig, ax = plt.subplots(figsize=((x1 - x0) * scale, (y1 - y0) * scale))
    ax.add_patch(plt.Rectangle((b["x0"], b["y0"]), b["x1"] - b["x0"], b["y1"] - b["y0"], fill=False, ec="k", lw=1))
    for it in G["items"]:
        mnx, mny, mxx, mxy = it["shape"].bounds
        if mxx < x0 or mnx > x1 or mxy < y0 or mny > y1:
            continue
        ls = [l for l in it["layers"] if l in layers]
        if not ls:
            continue
        if it["kind"] == "pour":
            if pours:
                for p in patch(it["shape"], fc=COL[ls[0]], ec="none", alpha=0.12):
                    ax.add_patch(p)
            continue
        if it["kind"] in ("via", "hole_pad"):
            for p in patch(it["shape"], fc="#555555", ec="none", alpha=0.8):
                ax.add_patch(p)
            for p in patch(it["hole"], fc="white", ec="none"):
                ax.add_patch(p)
        else:
            for p in patch(it["shape"], fc=COL[ls[0]], ec="none", alpha=0.75 if it["kind"] == "trace" else 0.95):
                ax.add_patch(p)
        if labels and it["kind"] in ("pad", "hole_pad") and labels != "refs" and it.get("net") and (x1 - x0) < 14:
            ax.text(it["x"], it["y"], it["net"][-10:], fontsize=3, ha="center", va="center")
    for h in G["holes"]:
        for p in patch(h["shape"], fc="white", ec="k", lw=0.6):
            ax.add_patch(p)
    if labels:
        for c in G["components"]:
            if x0 < c["x"] < x1 and y0 < c["y"] < y1 and c["layer"] in layers and c["ref"]:
                ax.text(c["x"], c["y"], c["ref"], fontsize=5 if (x1 - x0) > 30 else 7, ha="center", va="center", color="k", weight="bold")
    if extra:
        extra(ax)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.grid(lw=0.2, alpha=0.4)
    fig.savefig(out, dpi=dpi or 150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    a = sys.argv[1:]
    win = tuple(float(v) for v in a[1].split(",")) if len(a) > 1 and a[1] != "-" else None
    layers = tuple(a[2].split(",")) if len(a) > 2 else ("top", "bottom")
    draw(a[0], win, layers, a[3] if len(a) > 3 else "index.circuit.json")
