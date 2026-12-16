"""Routes the left side of the mini PC (40-pin header, microSD, buttons, activity LED) around the frozen core.

Every line here ended on the pads of the removed board-to-board connector, in a dense field of short traces and
vias. The lines of the header's outer column (even pins) and most card lines end in a column of vias at the core's
edge and get out easily. The lines of the inner column (odd pins) end behind that column, and only a few of them
can get out past it without moving core copper. So the lines the board needs go first (card, buttons, LED), then
the outer column, then the odd pins by how much they are used (I2C, SPI, the rest). A header pin that finds no
way stays unconnected: it is written to design/header-nc.json, which design/minipc.py reads.
Usage: python3 design/route/left.py"""
import json
import os

import board
from common import connect, drop, join_core, net_length, route_rest, save
from grid import SMALL, VIA
from shapely.geometry import box

w = board.load("left")
B = w.G["board"]
PLANE = {"GND"}
LED_X = -20.4
WIDE = {"VCC3V3_HDR": 0.4, "VCC5V0_SYS": 0.5, "VCC_SD": 0.4}
POWER = [("VCC_SD", ["top"]), ("VCC5V0_SYS", ["top", "bottom"]), ("VCC3V3_HDR", ["top", "inner3", "bottom"])]
NODES = int(os.environ.get("NODES", 2_000_000))
G = lambda *n: [f"CM4_GPIO{i}" for i in n]
FLAT = dict(allow_via=False, max_nodes=300_000)
ANY = dict(via=SMALL, via_cost=60.0, max_nodes=NODES)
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


# The power LED line used to run down the board edge on top, across the way out of every header line. It is
# laid again on inner3 just outside the core (that layer is closed there anyway by the core's 1.8 V trace).
led = "CM4_PI_LED_nPWR"
top_end, pad = (-16.25, 3.7), w.pads[("R50", "1")]
try:
    a, b = (LED_X, 4.0), (LED_X, pad["y"])
    connect(w, led, ("top", *top_end), ("top", *a), layers=["top"], allow_via=False)
    w.place_via(led, *a, via=SMALL)
    connect(w, led, ("inner3", *a), ("inner3", *b), layers=["inner3"], allow_via=False)
    w.place_via(led, *b, via=SMALL)
    connect(w, led, ("top", *b), ("top", pad["x"], pad["y"]), layers=["top"], allow_via=False)
except RuntimeError as e:
    failed.append((led, str(e)))
for net in w.pieces:
    if net != led:
        attempt(net, join_core, w, net, via=SMALL)
# no new vias right at the core's edge: that strip is the way out for everything
w.block_via(box(-20.8, B["y0"], -19.0, B["y1"]))

sig = [n for n in w.todo if w.todo[n] and n not in PLANE and n not in WIDE]
done = set()


def group(nets, tries, must):
    for net in nets:
        if net not in sig or net in done:
            continue
        done.add(net)
        if not lay(net, tries):
            (failed if must else nc).append((net, "no way out of the core") if must else net)


BOTTOM = [dict(FLAT, layers=["bottom"]), ANY]
# 1. the two buttons, from behind the via column
group(["CM4_nRPIBOOT", "RESETn"], [ANY], True)
# 2. the card. Its lines leave the core in another order than the socket's pads: clock, DAT3 and DAT2 keep their
#    order and stay on top all the way; DAT0 and DAT1 have to cross them and each other, on inner3
group(["CM4_SD_CLK", "CM4_SD_DAT3", "CM4_SD_DAT2"], [dict(FLAT, layers=["top"]), ANY], True)
group(["CM4_SD_CMD"], [ANY], True)
group(["CM4_SD_DAT0", "CM4_SD_DAT1"], [dict(layers=["top", "inner3"], layer_cost=dict(top=3.0), via=SMALL, via_cost=20.0, max_nodes=NODES), ANY], True)
group(["CM4_Pi_nLED_Activity"], [ANY], True)
# 3. the inner column, which has few ways out, before the outer column takes them: I2C, SPI, then the rest
group(G(2, 3), BOTTOM, False)
group(G(10, 9, 11), BOTTOM, False)
group(G(4, 17, 27, 22, 5, 6, 13, 19, 26) + ["CM4_ID_SD"], BOTTOM, False)
# 4. the header's outer column, on the bottom, each fan from its outside inwards
EVEN = [dict(FLAT, layers=["bottom"]), dict(FLAT, layers=["top"]), ANY]
north, south = G(21, 20, 16, 12) + ["CM4_ID_SC"] + G(7, 8, 25), G(14, 15, 18, 23, 24)
group([g[k] for k in range(len(north)) for g in (north, south) if k < len(g)], EVEN, False)
group(sorted(set(sig) - done), [dict(FLAT, layers=["top"]), ANY], True)               # between the new parts
for net, layers in POWER:
    if w.todo.get(net):
        if not lay(net, [dict(width=WIDE[net], layers=layers, max_nodes=NODES, via=VIA), dict(width=0.25, layers=layers, max_nodes=NODES, via=VIA),
                         dict(width=0.25, max_nodes=NODES, via=VIA)]):
            failed.append((net, "no route"))
for net in sorted(n for n in sig if n.startswith("CM4_SD_")):
    print(f"  {net}: {net_length(w, net):.1f} mm added")
zone = box(B["x0"] + 0.6, B["y0"] + 0.6, -20.45, B["y1"] - 0.6)
try:
    drop(w, "GND", w.region_mask(zone), 0.25)
except RuntimeError as e:
    failed.append(("GND", str(e)))
nc_file = board.ROOT / "design/header-nc.json"
nc += [n for n in (json.loads(nc_file.read_text()) if nc_file.exists() else []) if n not in w.todo]   # left out of the netlist earlier
nc_file.write_text(json.dumps(sorted(set(nc)), indent=1) + "\n")
print("header pins left unconnected:", sorted(nc))
print(len(failed), "failed")
for f in failed:
    print("  ", *f)
save(w, "left")
