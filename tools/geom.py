"""Reads a rendered circuit JSON into plain geometry (board coordinates, mm).

Every copper item is a dict with: kind (pad|hole_pad|trace|via|pour), net (name or None), layers (list), shape (shapely
geometry) plus kind-specific fields. Used by the checker, the router and the plots."""
import json
import math
from shapely.geometry import LineString, Point, Polygon, box
from shapely import affinity

LAYERS = ["top", "inner1", "inner2", "inner3", "inner4", "bottom"]


def _net_names(data):
    nets = {e["source_net_id"]: e["name"] for e in data if e["type"] == "source_net"}
    port_net = {}
    trace_net = {}
    for e in data:
        if e["type"] != "source_trace":
            continue
        names = {nets[n] for n in e.get("connected_source_net_ids", [])}
        if len(names) != 1:
            continue
        net = next(iter(names))
        trace_net[e["source_trace_id"]] = net
        for p in e.get("connected_source_port_ids", []):
            port_net[p] = net
    return port_net, trace_net


def _rect(x, y, w, h, rot=0.0):
    g = box(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    return affinity.rotate(g, rot, origin=(x, y)) if rot else g


def _pill(x, y, w, h, rot=0.0):
    r = min(w, h) / 2
    if w >= h:
        g = LineString([(x - (w / 2 - r), y), (x + (w / 2 - r), y)]).buffer(r, 16)
    else:
        g = LineString([(x, y - (h / 2 - r)), (x, y + (h / 2 - r))]).buffer(r, 16)
    return affinity.rotate(g, rot, origin=(x, y)) if rot else g


def load(path):
    data = json.load(open(path)) if isinstance(path, str) else path
    port_net, trace_net = _net_names(data)
    src = {e["source_component_id"]: e["name"] for e in data if e["type"] == "source_component"}
    comp = {e["pcb_component_id"]: e for e in data if e["type"] == "pcb_component"}
    ref_of = {k: src.get(v["source_component_id"]) for k, v in comp.items()}
    pcb_port = {e["pcb_port_id"]: e for e in data if e["type"] == "pcb_port"}
    board = next(e for e in data if e["type"] == "pcb_board")
    bx, by, bw, bh = board["center"]["x"], board["center"]["y"], board["width"], board["height"]
    out = dict(board=dict(x0=bx - bw / 2, x1=bx + bw / 2, y0=by - bh / 2, y1=by + bh / 2), items=[], holes=[], components=[])
    if board.get("outline"):
        xs, ys = [p["x"] for p in board["outline"]], [p["y"] for p in board["outline"]]
        out["board"] = dict(x0=min(xs), x1=max(xs), y0=min(ys), y1=max(ys))
    items = out["items"]

    def pad_net(e):
        port = pcb_port.get(e.get("pcb_port_id"), {})
        return port_net.get(port.get("source_port_id"))

    for e in data:
        t = e["type"]
        if t == "pcb_smtpad":
            s = e["shape"]
            if s == "circle":
                g = Point(e["x"], e["y"]).buffer(e["radius"], 24)
                w = h = 2 * e["radius"]
            elif s in ("rect", "rotated_rect"):
                g = _rect(e["x"], e["y"], e["width"], e["height"], e.get("ccw_rotation", 0))
                w, h = e["width"], e["height"]
            elif s in ("pill", "rotated_pill"):
                g = _pill(e["x"], e["y"], e["width"], e["height"], e.get("ccw_rotation", 0))
                w, h = e["width"], e["height"]
            elif s == "polygon":
                g = Polygon([(p["x"], p["y"]) for p in e["points"]])
                w = h = 0
            else:
                raise ValueError(f"pad shape {s}")
            items.append(dict(kind="pad", net=pad_net(e), layers=[e["layer"]], shape=g, x=e.get("x", g.centroid.x), y=e.get("y", g.centroid.y), w=w, h=h,
                              ref=ref_of.get(e.get("pcb_component_id")), names=e.get("port_hints", []), round=s == "circle"))
        elif t == "pcb_plated_hole":
            s = e["shape"]
            x, y = e["x"], e["y"]
            rot = e.get("ccw_rotation", 0)
            if s == "circle":
                g = Point(x, y).buffer(e["outer_diameter"] / 2, 32)
                hole = Point(x, y).buffer(e["hole_diameter"] / 2, 32)
            elif s in ("pill", "oval"):
                g = _pill(x, y, e["outer_width"], e["outer_height"], rot)
                hole = _pill(x, y, e["hole_width"], e["hole_height"], rot)
            elif s == "circular_hole_with_rect_pad":
                g = _rect(x, y, e["rect_pad_width"], e["rect_pad_height"], rot)
                hole = Point(x + e.get("hole_offset_x", 0), y + e.get("hole_offset_y", 0)).buffer(e["hole_diameter"] / 2, 32)
            elif s in ("pill_hole_with_rect_pad", "rotated_pill_hole_with_rect_pad"):
                g = _rect(x, y, e["rect_pad_width"], e["rect_pad_height"], e.get("rect_ccw_rotation", rot))
                hole = _pill(x + e.get("hole_offset_x", 0), y + e.get("hole_offset_y", 0), e["hole_width"], e["hole_height"], e.get("hole_ccw_rotation", rot))
            else:
                raise ValueError(f"plated hole shape {s}")
            items.append(dict(kind="hole_pad", net=pad_net(e), layers=list(LAYERS), shape=g, hole=hole, x=x, y=y,
                              ref=ref_of.get(e.get("pcb_component_id")), names=e.get("port_hints", [])))
        elif t == "pcb_via":
            net = trace_net.get(e.get("source_trace_id")) or e.get("net_name")
            items.append(dict(kind="via", net=net, layers=list(LAYERS), shape=Point(e["x"], e["y"]).buffer(e["outer_diameter"] / 2, 24),
                              hole=Point(e["x"], e["y"]).buffer(e["hole_diameter"] / 2, 24), x=e["x"], y=e["y"], d=e["outer_diameter"], drill=e["hole_diameter"]))
        elif t == "pcb_trace":
            net = trace_net.get(e.get("source_trace_id"))
            run = []
            for p in e["route"]:
                if p.get("route_type") != "wire":
                    continue
                if run and (run[-1]["layer"] != p["layer"] or abs(run[-1]["width"] - p["width"]) > 1e-9):
                    _emit_trace(items, run, net)
                    run = [run[-1] | dict(layer=p["layer"], width=p["width"])] if run[-1]["layer"] == p["layer"] else []
                run.append(p)
            _emit_trace(items, run, net)
        elif t == "pcb_copper_pour":
            b = e["brep_shape"]
            g = Polygon([(p["x"], p["y"]) for p in b["outer_ring"]["vertices"]], [[(p["x"], p["y"]) for p in r["vertices"]] for r in b.get("inner_rings", [])]).buffer(0)
            net = trace_net.get(e.get("source_trace_id")) or next((n["name"] for n in data if n["type"] == "source_net" and n["source_net_id"] == e.get("source_net_id")), None)
            items.append(dict(kind="pour", net=net, layers=[e["layer"]], shape=g))
        elif t == "pcb_hole":
            d = e.get("hole_diameter") or max(e.get("hole_width", 0), e.get("hole_height", 0))
            if e.get("hole_shape", "circle") in ("circle", "round"):
                g = Point(e["x"], e["y"]).buffer(d / 2, 32)
            else:
                g = _pill(e["x"], e["y"], e["hole_width"], e["hole_height"], e.get("ccw_rotation", 0))
            out["holes"].append(dict(shape=g, x=e["x"], y=e["y"], ref=ref_of.get(e.get("pcb_component_id"))))
    for k, c in comp.items():
        out["components"].append(dict(ref=ref_of[k], x=c["center"]["x"], y=c["center"]["y"], w=c["width"], h=c["height"], layer=c["layer"], rot=c.get("rotation", 0)))
    return out


def _emit_trace(items, run, net):
    if len(run) < 2:
        return
    pts = [(p["x"], p["y"]) for p in run]
    w = run[0]["width"]
    if all(math.dist(pts[0], q) < 1e-9 for q in pts):
        g = Point(pts[0]).buffer(w / 2, 12)
    else:
        g = LineString(pts).buffer(w / 2, 12)
    items.append(dict(kind="trace", net=net, layers=[run[0]["layer"]], shape=g, pts=pts, w=w))
