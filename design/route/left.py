"""Routes the left side of the mini PC (40-pin header, microSD, buttons, LEDs) from the core.

Every line here ended on the pads of the removed board-to-board connector, in a dense strip of short traces and
vias along the core's west edge. That strip is opened: each line is cut back to where it enters the strip
(x = -14.45), its vias and stubs in the strip go, and it is laid again from there. Steps:
 1. every line gets a way out of the strip to its west edge; a line that finds none goes ahead of the others in the
    next pass, until all are out;
 2. the new parts' ground pads get their via into the ground plane;
 3. buttons, LEDs, card and the supply lines;
 4. the header's lines, the outer ones first (river order); again, a line that finds no way goes first next time.
A header pin that still finds no way would stay unconnected and be written to design/header-nc.json, which
design/minipc.py reads (empty now).
Usage: python3 design/route/left.py"""
import copy
import json
import math
import os

import board
from common import connect, drop, join_core, net_length, route_rest, save
from grid import MICRO, SIG, SMALL, VIA
from shapely.geometry import Point, box
from ripup import Ripup
from strip import open_strip, pad_ground_vias

X_CUT = -14.45
X_EDGE = -20.4          # just outside the strip
ESCAPE_PASSES, HEADER_PASSES = 30, 8
core = json.loads((board.ROOT / "core/core.json").read_text())
netlist = json.loads((board.ROOT / "source/design/netlist.json").read_text())
LINES = sorted({n for c in netlist["components"] if c["ref"] in ("J7", "J8", "SW2", "SW3") for n in c["pins"].values()
                if n and (n.startswith("CM4_") or n == "RESETn")})
# also cut back: the two LED lines, and lines that only went to the connector and that no part uses now
UNUSED = ["CM4_SDA0", "CM4_SCL0", "SARADC_VIN2", "SARADC_VIN3", "VCCIO6"]
cuts, cut_vias, CUT = open_strip(core, LINES + ["CM4_PI_LED_nPWR", "CM4_Pi_nLED_Activity"] + UNUSED, X_CUT)
cut_vias += pad_ground_vias(core, json.loads((board.ROOT / "core/connector-pads.json").read_text()), -20.3, X_CUT)
print(f"strip opened: {len(CUT)} lines cut back to x = {X_CUT}, {len(cut_vias)} vias taken out; left as they are: {sorted(set(LINES) - set(CUT))}")
# Lines that cross the cut on a plane layer stay as they are up to their via in the strip; the stub from that via to the
# removed connector's pad goes.
for i, t in enumerate(core["traces"]):
    if t["net"] in LINES and t["net"] not in CUT and i not in cuts and t["route"][0]["layer"] in SIG \
            and all(-20.3 < p["x"] < X_CUT for p in t["route"]):
        cuts[i] = []
STRIP = box(-20.2, -13.5, X_CUT - 0.45, 8.0)     # new vias are allowed here
w = board.load("left", cuts=cuts, drop_vias=cut_vias, via_zone=STRIP, slack=0.0)
B = w.G["board"]
PLANE = {"GND"}
WIDE = {"VCC3V3_HDR": 0.4, "VCC5V0_SYS": 0.5, "VCC_SD": 0.4}
POWER = [("VCC_SD", ["top"]), ("VCC5V0_SYS", ["top", "bottom"]), ("VCC3V3_HDR", ["top", "inner3", "bottom"])]
NODES = int(os.environ.get("NODES", 2_000_000))
FLAT = dict(allow_via=False, max_nodes=300_000)
ANY = dict(via=MICRO, via_cost=30.0, max_nodes=NODES)
failed, nc = [], []


def attempt(net, fn, *a, **kw):
    try:
        fn(*a, **kw)
        return True
    except RuntimeError as e:
        failed.append((net, str(e)))
        return False


def lay(net, tries):
    """Tries the ways in turn; False if none works."""
    if not w.todo.get(net):
        return True
    for kw in tries:
        try:
            route_rest(w, net, **kw)
            return True
        except RuntimeError as e:
            err = str(e)
    return False


# Where each cut line enters the strip
ends = {}
for i, parts in cuts.items():
    net = core["traces"][i]["net"]
    for part in parts:
        for (x, y, l, wd), (xn, yn, _, _) in ((part[0], part[1]), (part[-1], part[-2])):
            if abs(x - X_CUT) < 1e-6 and xn > x and l in SIG:
                ends[(net, l, round(y, 2))] = (l, x, y)
for net in LINES:       # lines that cross the cut on a plane layer were not cut: they start from their via in the strip
    if net not in CUT and w.todo.get(net):
        for q in w.seeds[net]:
            if q[0] is None and STRIP.buffer(0.5).contains(Point(q[1], q[2])):
                ends[(net, "via", round(q[2], 2))] = q


def snapshot():
    return {l: w.own[l].copy() for l in SIG}, w.novia.copy(), copy.deepcopy(w.seeds), copy.deepcopy(w.todo), len(w.copper["traces"]), len(w.copper["vias"])


def restore(snap):
    for l in SIG:
        w.own[l][:] = snap[0][l]
    w.novia[:] = snap[1]
    w.seeds, w.todo = copy.deepcopy(snap[2]), copy.deepcopy(snap[3])
    del w.copper["traces"][snap[4]:], w.copper["vias"][snap[5]:]


# Step 1: every line gets its way out of the strip to the strip's west edge, on whatever layer has room. The lines
# already on the outer layers go first (straight out), the inner ones then drop into the gaps between them.
exits = [(None, X_EDGE, STRIP.bounds[1] + k * 0.05) for k in range(int((STRIP.bounds[3] - STRIP.bounds[1]) / 0.05))]
order = [k for k in sorted(ends, key=lambda k: (k[1] == "inner3", k[2])) if w.todo.get(k[0]) and k[0] != "CM4_PI_LED_nPWR"]
snap, best = snapshot(), None
for turn in range(ESCAPE_PASSES + 1):
    restore(snap)
    stuck, exit_y = [], {}
    for k in order:
        try:
            path = connect(w, k[0], ends[k], exits, via=MICRO, via_cost=10.0, max_nodes=400_000, greedy=1.0)
            w.seed(k[0], *path[-1])
            exit_y[k[0]] = path[-1][2]
        except RuntimeError:
            stuck.append(k)
    print(f"  way out of the strip, pass {turn}: {len(stuck)} lines without", [k[0] for k in stuck])
    if best is None or len(stuck) < best[0]:
        best = (len(stuck), list(order))
    if not stuck or turn == ESCAPE_PASSES:
        break
    # a line that found no way out goes ahead of the others next time; the last pass repeats the best order
    order = best[1] if turn == ESCAPE_PASSES - 1 else stuck + [k for k in order if k not in stuck]

# The power LED line is cut back like the others; its resistor R50 sits in the strip and is wired again from the cut.
led = "CM4_PI_LED_nPWR"
pad = w.pads[("R50", "1")]
w.seeds[led] = [q for q in w.seeds[led] if math.dist(q[1:], (pad["x"], pad["y"])) > 1e-6]
w.todo[led] = [("top", pad["x"], pad["y"], "R50", ("1",))]
for net in w.pieces:
    if net != led and net not in CUT:
        attempt(net, join_core, w, net, via=SMALL)

sig = [n for n in w.todo if w.todo[n] and n not in PLANE and n not in WIDE]
done = set()


def group(nets, tries, must):
    for net in nets:
        if net not in sig or net in done:
            continue
        done.add(net)
        if not lay(net, tries):
            (failed if must else nc).append((net, "no way out of the core") if must else net)


# Step 2: the new parts' ground pads get their via into the ground plane before any line is laid between them; a
# small part's ground pin sits between its other pins and is closed in once their lines are there.
zone = box(B["x0"] + 0.6, B["y0"] + 0.6, -20.45, B["y1"] - 0.6)
try:
    drop(w, "GND", w.region_mask(zone), 0.25)
except RuntimeError as e:
    failed.append(("GND", str(e)))

# Buttons, LEDs and the card go first, then the parts' own short nets and power; all of that then stays.
MUST = ["CM4_nRPIBOOT", "RESETn", led, "CM4_Pi_nLED_Activity", "CM4_SD_CLK", "CM4_SD_CMD", "CM4_SD_DAT0", "CM4_SD_DAT1", "CM4_SD_DAT2", "CM4_SD_DAT3"]
HEADER = [n for n in sig if n.startswith("CM4_") and n not in MUST]
failed += [(n, "no way out of the core") for n in Ripup(w).run([n for n in MUST if n in sig], ANY)]
done.update(MUST + HEADER)
group(sorted(set(sig) - done), [dict(FLAT, layers=["top"]), ANY], True)               # between the new parts
def power():
    for net, layers in POWER:
        if w.todo.get(net):
            if not lay(net, [dict(width=WIDE[net], layers=layers, max_nodes=NODES, via=VIA), dict(width=0.25, layers=layers, max_nodes=NODES, via=VIA),
                             dict(width=0.25, max_nodes=NODES, via=VIA)]):
                failed.append((net, "no route"))


power()


# Step 4, river order: of the lines turning south the southernmost leaves first, of those turning north the
# northernmost, so that no line has to cross in front of a neighbour that has not left yet.
def river(n):
    y, t = exit_y.get(n, 0.0), w.todo[n][0][2]
    return y if t < y else -y


HEADER.sort(key=river)
snap = snapshot()
for turn in range(HEADER_PASSES):
    restore(snap)
    nc = [n for n in HEADER if not lay(n, [ANY])]
    print(f"  header, pass {turn}: {len(nc)} lines without a way", nc)
    if not nc:
        break
    HEADER = nc + [n for n in HEADER if n not in nc]
for net in sorted(n for n in sig if n.startswith("CM4_SD_")):
    print(f"  {net}: {net_length(w, net):.1f} mm added")
nc_file = board.ROOT / "design/header-nc.json"
nc += [n for n in (json.loads(nc_file.read_text()) if nc_file.exists() else []) if n not in w.todo]   # left out of the netlist earlier
nc_file.write_text(json.dumps(sorted(set(nc)), indent=1) + "\n")
print("header pins left unconnected:", sorted(nc))
print(len(failed), "failed")
for f in failed:
    print("  ", *f)
save(w, "left", dict(drop_traces=sorted(cuts), drop_vias=[list(v) for v in cut_vias],
                     kept=[dict(net=core["traces"][i]["net"], route=[dict(x=x, y=y, layer=l, width=wd) for x, y, l, wd in part])
                           for i, parts in sorted(cuts.items()) for part in parts]))
