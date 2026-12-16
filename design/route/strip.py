"""Opens the strip of the core where the removed board-to-board connector J1 sat.

Each line of the header, the card and the buttons ran through that strip to a connector pad, and the pads' two
rows of vias and trace ends wall most of them in. With the connector gone that copper has no purpose, so every
such line is cut back to x_cut, where it leaves the dense core, and laid again from there. A line that crosses
x_cut on a plane layer, or more than once, is left as it is."""
from shapely.geometry import LineString, box

from grid import SIG


def open_strip(core, nets, x_cut, x_min=-30.0):
    """Returns (cuts, drop_vias, kept): cuts {trace index: [point lists that stay]}, the (x, y) of the vias that
    go, and the names of the nets that were cut."""
    stay = box(x_cut, -1e3, 1e3, 1e3)
    cuts, vias, done = {}, [], []
    for net in nets:
        mine = [(i, t) for i, t in enumerate(core["traces"]) if t["net"] == net]
        cross = []      # where the net's copper meets the cut line: (layer, y), points closer than 0.2 mm counted once
        for i, t in mine:
            for p0, p1 in zip(t["route"], t["route"][1:]):
                if min(p0["x"], p1["x"]) <= x_cut <= max(p0["x"], p1["x"]) and p0["layer"] == p1["layer"]:
                    y = p0["y"] if p0["x"] == p1["x"] else p0["y"] + (p1["y"] - p0["y"]) * (x_cut - p0["x"]) / (p1["x"] - p0["x"])
                    if not any(l == p0["layer"] and abs(y - yy) < 0.2 for l, yy in cross):
                        cross.append((p0["layer"], y))
        if len(cross) != 1 or cross[0][0] not in SIG:
            continue
        done.append(net)
        for i, t in mine:
            if min(p["x"] for p in t["route"]) >= x_cut:
                continue
            runs, run = [], []
            for p in t["route"]:
                if run and (run[-1]["layer"], run[-1]["width"]) != (p["layer"], p["width"]):
                    runs.append(run)
                    run = []
                run.append(p)
            runs.append(run)
            keep = []
            for run in runs:
                if len(run) < 2:
                    continue
                g = LineString([(p["x"], p["y"]) for p in run]).intersection(stay)
                for part in getattr(g, "geoms", [g]):
                    if part.geom_type == "LineString" and part.length > 1e-6:
                        keep.append([(x, y, run[0]["layer"], run[0]["width"]) for x, y in part.coords])
            cuts[i] = keep
        vias += [(v["x"], v["y"]) for v in core["vias"] if v["net"] == net and x_min < v["x"] < x_cut]
    return cuts, vias, done


def pad_ground_vias(core, pads, x0, x1):
    """Ground vias that sat in a ground pad of the removed connector and have no trace: with the pad gone they only
    stitch the ground planes, which the other ground vias around them do as well."""
    out = []
    for v in core["vias"]:
        if v["net"] != "GND" or not x0 < v["x"] < x1:
            continue
        on = any(p["ref"] == "J1" and p["net"] == "GND" and abs(v["x"] - p["x"]) <= p["w"] / 2 + 0.13 and abs(v["y"] - p["y"]) <= p["h"] / 2 + 0.13
                 for p in pads)
        used = any(t["net"] == "GND" and any(abs(q["x"] - v["x"]) + abs(q["y"] - v["y"]) < 0.2 for q in t["route"]) for t in core["traces"])
        if on and not used:
            out.append((v["x"], v["y"]))
    return out
