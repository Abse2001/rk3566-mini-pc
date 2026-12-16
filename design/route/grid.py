"""Grid router for the copper added around the frozen core.

The core's traces, vias and planes are obstacles that never move. New copper is searched on a 0.05 mm grid on the
three signal layers (top, inner3, bottom) with A*; every result is checked afterwards with exact geometry
(tools/check.py). A window is one side of the board (left or right of the core)."""
import heapq
import json
import math
from pathlib import Path

import numpy as np
import shapely
from scipy import ndimage
from shapely.geometry import LineString, Point, Polygon, box

ROOT = Path(__file__).resolve().parents[2]
STEP = 0.05
SIG = ["top", "inner3", "bottom"]
LAYERS = ["top", "inner1", "inner2", "inner3", "inner4", "bottom"]
CLEAR = 0.127          # copper to copper
SLACK = 0.03           # grid slack, so the exact checker always sees CLEAR
HOLE_CLEAR = 0.2       # drilled hole edge to other copper (JLCPCB)
NPTH_CLEAR = 0.3       # unplated hole edge to copper
EDGE_CLEAR = 0.3
W = 0.1                # default signal width
VIA = dict(d=0.5, hole=0.3)
MICRO = dict(d=0.25, hole=0.15)   # the core's via, used in pads
SMALL = dict(d=0.4, hole=0.2)       # signal via where room is short
BLOCK = -1


def via_reach(d, hole):
    """Radius around a via centre that other-net trace centres (width W) must stay out of."""
    return max(d / 2 + CLEAR, hole / 2 + HOLE_CLEAR) + W / 2 + SLACK


class Window:
    def __init__(self, x0, x1, y0, y1, nets):
        self.x0, self.y0 = x0, y0
        self.nx = int(round((x1 - x0) / STEP)) + 1
        self.ny = int(round((y1 - y0) / STEP)) + 1
        self.box = box(x0, y0, x1, y1)
        self.net_id = {n: i + 1 for i, n in enumerate(sorted(nets))}
        self.own = {l: np.zeros((self.ny, self.nx), np.int32) for l in SIG}
        self.novia = np.zeros((self.ny, self.nx), bool)   # no new via here (core planes, parts' keep-outs)
        self.seeds = {}       # net -> list of (layer or None for all, x, y)
        self.copper = dict(traces=[], vias=[])
        self.slack = SLACK     # extra distance kept between copper, for the grid's rounding

    # ---- grid helpers ----
    def ix(self, x):
        return int(round((x - self.x0) / STEP))

    def iy(self, y):
        return int(round((y - self.y0) / STEP))

    def xy(self, ix, iy):
        return round(self.x0 + ix * STEP, 4), round(self.y0 + iy * STEP, 4)

    def _mask(self, g):
        """Boolean mask of the grid cells inside geometry g, with its array slice."""
        mnx, mny, mxx, mxy = g.bounds
        i0, i1 = max(0, int(math.floor((mnx - self.x0) / STEP))), min(self.nx - 1, int(math.ceil((mxx - self.x0) / STEP)))
        j0, j1 = max(0, int(math.floor((mny - self.y0) / STEP))), min(self.ny - 1, int(math.ceil((mxy - self.y0) / STEP)))
        if i1 < i0 or j1 < j0:
            return None, None
        xs = self.x0 + np.arange(i0, i1 + 1) * STEP
        ys = self.y0 + np.arange(j0, j1 + 1) * STEP
        X, Y = np.meshgrid(xs, ys)
        shapely.prepare(g)
        return (slice(j0, j1 + 1), slice(i0, i1 + 1)), shapely.contains_xy(g, X, Y)

    def claim(self, g, layers, net):
        """Marks geometry g (already grown by its clearance) as belonging to net (name, or None = nobody may pass)."""
        k = BLOCK if net is None else self.net_id[net]
        sl, m = self._mask(g)
        if sl is None:
            return
        for l in layers:
            if l not in self.own:
                continue
            o = self.own[l][sl]
            o[m & (o != 0) & (o != k)] = BLOCK
            o[m & (o == 0)] = k

    def add_copper(self, g, layers, net, clear=CLEAR):
        self.claim(g.buffer(clear + W / 2 + self.slack), layers, net)

    def add_via(self, x, y, d, hole, net):
        self.claim(Point(x, y).buffer(via_reach(d, hole)), SIG, net)
        self.block_via(Point(x, y).buffer(hole / 2 + 0.4))   # drilled holes keep 0.2 mm apart, whatever their nets

    def add_hole(self, g):
        gg = g.buffer(NPTH_CLEAR + W / 2 + SLACK)
        self.claim(gg, SIG, None)
        sl, m = self._mask(g.buffer(0.6))
        if sl is not None:
            self.novia[sl] |= m

    def block_via(self, g):
        sl, m = self._mask(g)
        if sl is not None:
            self.novia[sl] |= m

    def seed(self, net, layer, x, y):
        self.seeds.setdefault(net, []).append((layer, x, y))

    # ---- search ----
    def passable(self, nets, extra=0.0):
        """Per layer: cells where a trace centre of these nets may be. extra = half width beyond W/2."""
        ids = [self.net_id[n] for n in nets]
        out = {}
        r = int(math.ceil(extra / STEP - 1e-9))
        for l in SIG:
            m = (self.own[l] == 0)
            for k in ids:
                m |= self.own[l] == k
            if r > 0:
                yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
                m = ndimage.binary_erosion(m, structure=(xx * xx + yy * yy) <= r * r, border_value=0)
            out[l] = m
        return out

    def via_ok(self, nets, via=VIA):
        # the via's pad keeps CLEAR from other copper, its hole HOLE_CLEAR; a grid with no slack of its own gets the
        # rounding margin here, since the hole rule has none to spare
        r = int(math.ceil((max(via["d"] / 2, via["hole"] / 2 + HOLE_CLEAR - CLEAR) - W / 2 + SLACK - self.slack) / STEP - 1e-9))
        p = self.passable(nets)
        yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
        k = (xx * xx + yy * yy) <= r * r
        ok = ~self.novia
        for l in SIG:
            ok &= ndimage.binary_erosion(p[l], structure=k, border_value=0)
        return ok

    def route(self, net, starts, goals, width=W, layers=SIG, via=VIA, allow_via=True, friends=(), bias=None, via_cost=24.0,
              layer_cost=None, max_nodes=3_000_000, greedy=1.5, via_bias=None):
        """A* from any start to any goal. starts/goals: (layer or None, x, y). Returns [(layer, x, y), ...] or None.
        bias: optional per-layer float arrays added to the step cost (used to keep a pair together)."""
        nets = (net, *friends)
        P = self.passable(nets, max(0.0, width / 2 - W / 2))
        V = self.via_ok(nets, via) if allow_via else None
        L = [l for l in SIG if l in layers]
        lc = dict(top=1.0, inner3=1.08, bottom=1.0)
        if layer_cost:
            lc.update(layer_cost)
        goal, start_xy = {}, {}
        for l, x, y in goals:
            for ll in (L if l is None else [l]):
                if ll in L:
                    goal[(ll, self.iy(y), self.ix(x))] = (x, y)
        if not goal:
            return None
        # heuristic: straight-line distance to the nearest goal (never more than the real cost)
        far = np.ones((self.ny, self.nx), bool)
        for (_, gj, gi) in goal:
            far[gj, gi] = False
        H = (0.5858 * ndimage.distance_transform_cdt(far, metric="chessboard") + 0.4142 * ndimage.distance_transform_cdt(far, metric="taxicab")) * greedy

        def h(j, i):
            return H[j, i]

        DIRS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
        COST = [1.0, 1.4142] * 4
        pq, best, prev = [], {}, {}
        free_layer_change = set()   # cells of the net's own through holes / vias: layer change is free there
        for l, x, y in list(starts) + list(goals) + self.seeds.get(net, []):
            if l is None:
                free_layer_change.add((self.iy(y), self.ix(x)))
        for l, x, y in starts:
            for ll in (L if l is None else [l]):
                if ll in L:
                    s = (ll, self.iy(y), self.ix(x), 8)
                    start_xy[s[:3]] = (x, y)
                    best[s] = 0.0
                    heapq.heappush(pq, (h(s[1], s[2]), 0.0, s))
        n = 0
        while pq:
            f, g, s = heapq.heappop(pq)
            if g > best.get(s, 1e18):
                continue
            l, j, i, d = s
            if (l, j, i) in goal:
                path = [s]
                while s in prev:
                    s = prev[s]
                    path.append(s)
                path.reverse()
                out = [(a, *self.xy(c, b)) for a, b, c, _ in path]
                # the ends are the exact pad / via centres, which need not lie on the grid
                sx, sy = start_xy[path[0][:3]]
                ex, ey = goal[(l, j, i)]
                if (out[0][1], out[0][2]) != (sx, sy):
                    out.insert(0, (out[0][0], sx, sy))
                if (out[-1][1], out[-1][2]) != (ex, ey):
                    out.append((out[-1][0], ex, ey))
                return out
            n += 1
            if n > max_nodes:
                return None
            pl = P[l]
            bl = bias[l] if bias else None
            for k in range(8):
                if d != 8:
                    turn = min((k - d) % 8, (d - k) % 8)
                    if turn > 1:
                        continue
                else:
                    turn = 0
                jj, ii = j + DIRS[k][1], i + DIRS[k][0]
                if not (0 <= jj < self.ny and 0 <= ii < self.nx) or not pl[jj, ii]:
                    if (l, jj, ii) not in goal:
                        continue
                if k % 2 == 1 and not (pl[j, ii] and pl[jj, i]):
                    continue
                c = COST[k] * lc[l] + 0.3 * turn + (bl[jj, ii] if bl is not None else 0.0)
                t = (l, jj, ii, k)
                ng = g + c
                if ng < best.get(t, 1e18):
                    best[t] = ng
                    prev[t] = s
                    heapq.heappush(pq, (ng + h(jj, ii), ng, t))
            fl = (j, i) in free_layer_change
            if fl or (allow_via and V[j, i]):
                for ll in L:
                    if ll != l and (fl or P[ll][j, i]):
                        t = (ll, j, i, 8)
                        ng = g + (0.0 if fl else via_cost + (via_bias[j, i] if via_bias is not None else 0.0))
                        if ng < best.get(t, 1e18):
                            best[t] = ng
                            prev[t] = s
                            heapq.heappush(pq, (ng + h(j, i), ng, t))
        return None

    def route_to_mask(self, net, start, mask, width=W, max_cost=400.0):
        """Shortest path on the start's layer from start to any cell where mask is set (for a pad's plane via)."""
        P = self.passable((net,), max(0.0, width / 2 - W / 2))[start[0]]
        s = (self.iy(start[2]), self.ix(start[1]))
        best, prev, pq = {s: 0.0}, {}, [(0.0, s)]
        DIRS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
        while pq:
            g, c = heapq.heappop(pq)
            if g > best[c]:
                continue
            j, i = c
            if mask[j, i]:
                path = [c]
                while c in prev:
                    c = prev[c]
                    path.append(c)
                path.reverse()
                out = [(start[0], *self.xy(i2, j2)) for j2, i2 in path]
                if (out[0][1], out[0][2]) != (start[1], start[2]):
                    out.insert(0, start)
                return out
            if g > max_cost:
                return None
            for k, (di, dj) in enumerate(DIRS):
                jj, ii = j + dj, i + di
                if not (0 <= jj < self.ny and 0 <= ii < self.nx) or not P[jj, ii]:
                    continue
                if k % 2 == 1 and not (P[j, ii] and P[jj, i]):
                    continue
                ng = g + (1.4142 if k % 2 else 1.0)
                if ng < best.get((jj, ii), 1e18):
                    best[(jj, ii)] = ng
                    prev[(jj, ii)] = c
                    heapq.heappush(pq, (ng, (jj, ii)))
        return None

    def region_mask(self, g):
        m = np.zeros((self.ny, self.nx), bool)
        sl, mm = self._mask(g)
        if sl is not None:
            m[sl] = mm
        return m

    # ---- committing results ----
    def commit(self, net, path, width=W, via=VIA):
        """Adds a routed path as copper: one trace per layer run, a via at each layer change."""
        runs, cur = [], [path[0]]
        for a, b in zip(path, path[1:]):
            if a[0] != b[0]:
                runs.append(cur)
                own_hole = any(l is None and abs(x - a[1]) < 1e-6 and abs(y - a[2]) < 1e-6 for l, x, y in self.seeds.get(net, []))
                if not own_hole:
                    self.copper["vias"].append(dict(x=a[1], y=a[2], d=via["d"], hole=via["hole"], net=net))
                    self.add_via(a[1], a[2], via["d"], via["hole"], net)
                    self.seed(net, None, a[1], a[2])
                cur = [b]
            else:
                cur.append(b)
        runs.append(cur)
        for r in runs:
            pts = simplify([(x, y) for _, x, y in r])
            if len(pts) < 2:
                continue
            self.add_trace(net, r[0][0], pts, width)

    def add_trace(self, net, layer, pts, width=W):
        self.copper["traces"].append(dict(net=net, route=[dict(x=x, y=y, width=width, layer=layer) for x, y in pts]))
        self.claim(LineString(pts).buffer(width / 2 + CLEAR + W / 2 + self.slack), [layer], net)
        for x, y in pts:
            self.seed(net, layer, x, y)

    def place_via(self, net, x, y, via=VIA):
        self.copper["vias"].append(dict(x=x, y=y, d=via["d"], hole=via["hole"], net=net))
        self.add_via(x, y, via["d"], via["hole"], net)
        self.seed(net, None, x, y)


def simplify(pts):
    out = [pts[0]]
    for p in pts[1:]:
        if p == out[-1]:
            continue
        if len(out) >= 2:
            (ax, ay), (bx, by) = out[-2], out[-1]
            if abs((bx - ax) * (p[1] - by) - (by - ay) * (p[0] - bx)) < 1e-9 and (bx - ax) * (p[0] - bx) + (by - ay) * (p[1] - by) > 0:
                out[-1] = p
                continue
        out.append(p)
    return out


def length(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
