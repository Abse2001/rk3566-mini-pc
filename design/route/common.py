"""Shared routing steps: pairs laid as two parallel traces, nets routed pad by pad, saving the result."""
import json
import math

from shapely.geometry import LineString

from grid import MICRO, ROOT, SIG, SMALL, VIA, W, length, simplify


def pin(w, ref, n):
    it = w.pads[(ref, f"pin{n}" if isinstance(n, int) else n)]
    return (None if it["kind"] == "hole_pad" else it["layers"][0], it["x"], it["y"])


def offset(pts, d):
    """Parallel copy of a polyline, d to the left of its direction (mitred corners)."""
    g = LineString(pts).offset_curve(d, join_style=2, mitre_limit=5)
    out = [(round(x, 4), round(y, 4)) for x, y in g.coords]
    if math.dist(out[0], pts[0]) > math.dist(out[-1], pts[0]):
        out.reverse()
    return out


def lay_pair(w, layer, p, n, centre, pitch, p_left=True):
    """Lays a coupled pair along a centre line (checked against the obstacle map first)."""
    ok = w.passable((p, n), pitch / 2)[layer]
    ls = LineString(centre)
    for k in range(int(ls.length / 0.025) + 1):
        q = ls.interpolate(k * 0.025)
        if not ok[w.iy(q.y), w.ix(q.x)]:
            raise RuntimeError(f"pair {p}/{n} blocked at ({q.x:.2f}, {q.y:.2f}) on {layer}")
    a, b = offset(centre, pitch / 2), offset(centre, -pitch / 2)
    pp, nn = (a, b) if p_left else (b, a)
    w.add_trace(p, layer, pp)
    w.add_trace(n, layer, nn)
    return pp, nn


def connect(w, net, a, b, **kw):
    """Routes net from point(s) a to point(s) b and commits it. Points: (layer or None, x, y)."""
    a = a if isinstance(a, list) else [a]
    b = b if isinstance(b, list) else [b]
    path = w.route(net, a, b, **kw)
    if path is None:
        raise RuntimeError(f"no route for {net} from {a[0]} to {b[0]}")
    w.commit(net, path, kw.get("width", W), kw.get("via", VIA))
    return path


def attach(w, net, pad, **kw):
    """Routes a pad to the nearest existing copper of its net (anything already seeded)."""
    seeds = [s for s in w.seeds.get(net, []) if (s[1], s[2]) != (pad[1], pad[2]) and (s[0] is None or s[0] in SIG)]
    seeds.sort(key=lambda s: math.dist((s[1], s[2]), (pad[1], pad[2])))
    return connect(w, net, pad, seeds[:kw.pop("nearest", 400)], **kw)


def buddy(w, path, reach=24, weight=0.08):
    """Step-cost field that pulls a second trace alongside an already routed one (its pair partner)."""
    import numpy as np
    from scipy import ndimage
    out = {}
    for l in SIG:
        m = np.ones((w.ny, w.nx), bool)
        cells = [(w.iy(y), w.ix(x)) for ll, x, y in path if ll == l]
        if not cells:
            out[l] = np.full((w.ny, w.nx), reach * weight, np.float32)
            continue
        jj, ii = zip(*cells)
        m[list(jj), list(ii)] = False
        d = ndimage.distance_transform_edt(m)
        out[l] = (np.clip(d - 5, 0, reach) * weight).astype(np.float32)
    return out


def route_pair(w, p, n, a_p, b_p, a_n, b_n, **kw):
    """Routes a loosely coupled pair: the first member freely, the second pulled alongside it."""
    path = connect(w, p, a_p, b_p, **kw)
    connect(w, n, a_n, b_n, bias=buddy(w, path), **kw)
    lp, ln = net_length(w, p), net_length(w, n)
    print(f"  pair {p} / {n}: {lp:.2f} / {ln:.2f} mm")


def cpair(w, p, n, layer, a, b, pitch=0.3, way=()):
    """A coupled pair on one layer. a, b = (p point, n point, (x, y) where the coupled run starts / ends, lead).
    The centre line is searched as one wide trace and the two members are laid either side of it. With lead set,
    the run starts midway between the two pads (pads next to each other); otherwise each member is joined to its
    pad by a short trace of its own. way: centre points the run must pass through, in order."""
    (ap, an, la, lead_a), (bp, bn, lb, lead_b) = a, b
    centre = []
    stops = [la, *way, lb]
    for s, g in zip(stops, stops[1:]):
        path = w.route(p, [(layer, *s)], [(layer, *g)], width=W + pitch, layers=[layer], allow_via=False, friends=(n,), max_nodes=1_500_000)
        if path is None:
            raise RuntimeError(f"no room for the pair between ({s[0]:.2f}, {s[1]:.2f}) and ({g[0]:.2f}, {g[1]:.2f}) on {layer}")
        centre += [(x, y) for _, x, y in path][1 if centre else 0:]
    mid = lambda u, v: ((u[1] + v[1]) / 2, (u[2] + v[2]) / 2)  # noqa: E731
    if lead_a:
        centre.insert(0, mid(ap, an))
    if lead_b:
        centre.append(mid(bp, bn))
    centre = simplify(centre)

    def turn(o, u, v):   # > 0: v is anticlockwise from u, seen from o
        c = (u[1] - o[0]) * (v[2] - o[1]) - (u[2] - o[1]) * (v[1] - o[0])
        return 0 if abs(c) < 1e-6 else (1 if c > 0 else -1)
    # which side p runs on (+1 left): at the start the pads lie behind the run, at the end ahead of it
    sa, sb = turn(la, ap, an), -turn(lb, bp, bn)
    if sa and sb and sa != sb:
        raise RuntimeError(f"pair {p}/{n} would arrive twisted")
    if not (sa or sb):
        raise RuntimeError(f"pair {p}/{n}: cannot tell the sides apart at either end")
    lp, ln = offset(centre, pitch / 2), offset(centre, -pitch / 2)
    if (sa or sb) < 0:
        lp, ln = ln, lp
    w.add_trace(p, layer, lp)
    w.add_trace(n, layer, ln)
    ends = [(net, end, pad) for net, line, pa, pb in ((p, lp, ap, bp), (n, ln, an, bn)) for end, pad in ((line[0], pa), (line[-1], pb))]
    for net, end, pad in sorted(ends, key=lambda e: math.dist(e[1], e[2][1:])):   # the nearer pad first, so it is not walled in
        gap = math.dist(end, pad[1:])
        if 1e-6 < gap < 0.3:
            w.add_trace(net, layer, [end, tuple(pad[1:])])   # inside the pad or via itself
        elif gap >= 0.3:
            connect(w, net, (layer, *end), pad, layers=[layer], allow_via=False, max_nodes=400_000)
    a_len, b_len = net_length(w, p), net_length(w, n)
    print(f"  pair {p} / {n} on {layer}: {a_len:.2f} / {b_len:.2f} mm (difference {abs(a_len - b_len):.2f})")
    return lp, ln


def pad_via(w, net, ref, n, dx=0.0, dy=0.0, via=MICRO, width=W, todo=True):
    """A via in (or just off) a pad. The via takes the pad's place on the net's to-do list, unless the caller
    connects it itself (todo=False)."""
    t = next(t for t in w.todo[net] if t[3] == ref and (f"pin{n}" in t[4] or str(n) in t[4]))
    w.todo[net].remove(t)
    layer, x, y = t[:3]
    vx, vy = round(x + dx, 3), round(y + dy, 3)
    w.copper["vias"].append(dict(x=vx, y=vy, d=via["d"], hole=via["hole"], net=net))
    w.add_via(vx, vy, via["d"], via["hole"], net)
    if dx or dy:
        w.copper["traces"].append(dict(net=net, route=[dict(x=q[0], y=q[1], width=width, layer=layer) for q in ((x, y), (vx, vy))]))
    if todo:
        w.todo[net].append((None, vx, vy, ref, t[4]))
    return (None, vx, vy)


def join_core(w, net, **kw):
    """Joins the pieces a core net fell into when its connector pad went (the traces met only on the pad)."""
    have = set(w.seeds.get(net, []))
    for piece in w.pieces.get(net, [])[1:]:
        mine = [q for q in piece if q in have]
        rest = [q for q in w.seeds[net] if q not in set(piece)]
        if mine and rest:
            connect(w, net, mine[:300], sorted(rest, key=lambda s: math.dist(s[1:], mine[0][1:]))[:400], **kw)


def route_rest(w, net, **kw):
    """Connects every pad of the net that has no copper yet, nearest first, into one tree."""
    todo = list(w.todo.get(net, []))
    if not todo:
        return
    if not w.seeds.get(net):
        t = todo.pop(0)
        w.seed(net, t[0], t[1], t[2])
    while todo:
        done = w.seeds[net]
        todo.sort(key=lambda t: min(math.dist((t[1], t[2]), (s[1], s[2])) for s in done))
        t = todo.pop(0)
        # only copper a route can end on: the plane layers carry a few core signals, but nothing new joins there
        ends = [s for s in done if s[0] is None or s[0] in SIG]
        near = sorted(ends, key=lambda s: math.dist((t[1], t[2]), (s[1], s[2])))
        if any(abs(s[1] - t[1]) < 1e-6 and abs(s[2] - t[2]) < 1e-6 and s[0] in (t[0], None) for s in near):
            continue   # already reached by earlier copper
        # from the copper to the pad: ends walled in by the core give up at once, where a search from the
        # pad would fill the whole board looking for a way to them
        connect(w, net, near, t[:3], **kw)
        w.seed(net, t[0], t[1], t[2])
    w.todo[net] = []


def take(w, net, ref, n):
    """Removes one pad from the net's to-do list and returns it as a route point."""
    for t in w.todo.get(net, []):
        if t[3] == ref and (f"pin{n}" in t[4] or str(n) in t[4]):
            w.todo[net].remove(t)
            return t[:3]
    raise KeyError((net, ref, n))


def drop(w, net, region, width=0.2, via=VIA, fallback=((0.2, SMALL), (W, SMALL))):
    """Gives every remaining pad of a plane net a way into its plane: the nearest spot inside region where a
    via fits, or a via / through hole of the net that is already there. Where the given width and via find no
    spot, each (width, via) of fallback is tried in turn, for that pad only."""
    import numpy as np
    for t in list(w.todo.get(net, [])):
        if t[0] is None:
            continue   # through-hole pad or via: it meets the plane directly
        have = np.zeros((w.ny, w.nx), bool)
        for l, x, y in w.seeds.get(net, []):
            if l is None:
                have[w.iy(y), w.ix(x)] = True
        have &= region
        for wd, v in ((width, via), *fallback):
            ok = (w.via_ok((net,), v) & region) | have
            path = w.route_to_mask(net, t[:3], ok, wd)
            if path is not None:
                break
        else:
            raise RuntimeError(f"no plane via for {net} at {t[3]}.{t[4][-1]}")
        if len(path) > 1:
            w.add_trace(net, t[0], simplify([(x, y) for _, x, y in path]), wd)
        j, i = w.iy(path[-1][2]), w.ix(path[-1][1])
        if not have[j, i]:
            w.place_via(net, path[-1][1], path[-1][2], v)
    w.todo[net] = []


def net_length(w, net):
    return sum(length([(p["x"], p["y"]) for p in t["route"]]) for t in w.copper["traces"] if t["net"] == net)


def save(w, name, extra=None):
    out = dict(traces=w.copper["traces"], vias=w.copper["vias"], **(extra or {}))
    (ROOT / "ext").mkdir(exist_ok=True)
    (ROOT / f"ext/{name}.json").write_text(json.dumps(out, separators=(",", ":")))
    print(f"saved ext/{name}.json: {len(out['traces'])} traces, {len(out['vias'])} vias")


def debug_map(w, nets, win, out):
    """Picture of what the router sees for these nets: white free, green own, grey taken."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    x0, y0, x1, y1 = win
    ids = [w.net_id[n] for n in nets]
    fig, axs = plt.subplots(1, 3, figsize=(21, 7 * (y1 - y0) / (x1 - x0) + 0.5))
    for ax, l in zip(axs, SIG):
        o = w.own[l][w.iy(y0):w.iy(y1) + 1, w.ix(x0):w.ix(x1) + 1]
        img = np.full(o.shape + (3,), 255, np.uint8)
        img[o != 0] = (150, 150, 150)
        img[o == -1] = (90, 90, 90)
        for k in ids:
            img[o == k] = (80, 200, 80)
        ax.imshow(img, origin="lower", extent=(x0, x1, y0, y1), interpolation="nearest")
        ax.set_title(l)
    fig.savefig(out, dpi=70, bbox_inches="tight")
