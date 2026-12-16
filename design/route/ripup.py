"""Rip-up and reroute for a set of lines that compete for the same room.

Lines are laid one after another. When one finds no way, it is laid as if the others were not there (preferring to
disturb little), the lines it then collides with are taken out and queued again. Room that lines were pushed out of
gets dearer each time, which spreads the lines out; each line may push others only a few times, so the process ends."""
import copy

import numpy as np
from shapely.geometry import LineString

from common import route_rest
from grid import SIG, W


class Ripup:
    def __init__(self, w, penalty=15.0, max_rips=6, history=1.5):
        self.w, self.penalty, self.max_rips = w, penalty, max_rips
        self.own = {l: w.own[l].copy() for l in SIG}
        self.novia = w.novia.copy()
        self.seeds = copy.deepcopy(w.seeds)
        self.todo = copy.deepcopy(w.todo)
        self.n0 = (len(w.copper["traces"]), len(w.copper["vias"]))
        self.laid = {}          # net -> (traces, vias, seeds added)
        self.rips = {}
        self.h, self.hist = history, {l: np.zeros(w.own[l].shape) for l in SIG}   # grows where lines were displaced

    def _lay(self, net, kw):
        w = self.w
        a, b, s = len(w.copper["traces"]), len(w.copper["vias"]), len(w.seeds.get(net, []))
        try:
            route_rest(w, net, **dict(kw, bias={l: self.hist[l] + kw["bias"][l] for l in SIG} if "bias" in kw else self.hist))
        except RuntimeError:
            if len(w.copper["traces"]) != a or len(w.copper["vias"]) != b:     # a line with several pads, laid in part
                del w.copper["traces"][a:], w.copper["vias"][b:]
                self._rebuild()
            return False
        self.laid[net] = (w.copper["traces"][a:], w.copper["vias"][b:], w.seeds[net][s:])
        return True

    def _rebuild(self, first=None):
        """Grid = the state before any of these lines, plus the laid lines that still fit; returns the ones that do not."""
        w = self.w
        for l in SIG:
            w.own[l][:] = self.own[l]
        w.novia[:] = self.novia
        w.seeds = copy.deepcopy(self.seeds)
        del w.copper["traces"][self.n0[0]:], w.copper["vias"][self.n0[1]:]
        out = []
        for net in ([first] if first else []) + [n for n in self.laid if n != first]:
            traces, vias, seeds = self.laid[net]
            if net != first and not self._fits(net, traces, vias):
                out.append(net)
                continue
            for v in vias:
                w.add_via(v["x"], v["y"], v["d"], v["hole"], net)
            for t in traces:
                w.add_trace(net, t["route"][0]["layer"], [(p["x"], p["y"]) for p in t["route"]], t["route"][0]["width"])
                del w.copper["traces"][-1]
            w.copper["traces"] += traces
            w.copper["vias"] += vias
            w.seeds.setdefault(net, []).extend(seeds)
            w.todo[net] = []
        for net in out:
            for t in self.laid[net][0]:          # the room this line had was wanted by another: make it dearer
                sl, m = w._mask(LineString([(p["x"], p["y"]) for p in t["route"]]).buffer(0.15))
                if sl is not None:
                    self.hist[t["route"][0]["layer"]][sl] += self.h * m
            del self.laid[net]
            w.todo[net] = copy.deepcopy(self.todo[net])
        return out

    def _fits(self, net, traces, vias):
        w = self.w
        k = w.net_id[net]
        for t in traces:
            o = w.own[t["route"][0]["layer"]]
            for p, q in zip(t["route"], t["route"][1:]):
                n = max(1, int(max(abs(q["x"] - p["x"]), abs(q["y"] - p["y"])) / 0.05))
                for s in range(n + 1):
                    c = o[w.iy(p["y"] + (q["y"] - p["y"]) * s / n), w.ix(p["x"] + (q["x"] - p["x"]) * s / n)]
                    if c != 0 and c != k:
                        return False
        if vias:
            for v in vias:
                ok = w.via_ok((net,), dict(d=v["d"], hole=v["hole"]))
                if not ok[w.iy(v["y"]), w.ix(v["x"])]:
                    return False
        return True

    def run(self, order, kw, log=print):
        w = self.w
        queue, failed = [n for n in order if w.todo.get(n)], []
        while queue:
            net = queue.pop(0)
            if self._lay(net, kw):
                continue
            if self.rips.get(net, 0) >= self.max_rips:
                failed.append(net)
                continue
            # as if the other lines were not there, but paying for every cell of theirs it takes
            now = {l: w.own[l].copy() for l in SIG}
            now_novia = w.novia.copy()
            for l in SIG:
                w.own[l][:] = self.own[l]
            w.novia[:] = self.novia
            bias = {l: np.where(now[l] != self.own[l], self.penalty, 0.0) for l in SIG}
            ok = self._lay(net, dict(kw, bias=bias))
            if not ok:
                for l in SIG:
                    w.own[l][:] = now[l]
                w.novia[:] = now_novia
                failed.append(net)
                continue
            out = self._rebuild(first=net)
            self.rips[net] = self.rips.get(net, 0) + 1
            log(f"  {net} pushes out {out}")
            queue += out
        return failed
