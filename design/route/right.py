"""Routes the right side of the mini PC (HDMI, USB, Ethernet, USB-C power) around the frozen core.
Usage: python3 design/route/right.py"""
import json
import sys

import board
from common import connect, cpair, join_core, drop, lay_pair, net_length, pad_via, pin, route_rest, save, take
from shapely.geometry import Point, box
from shapely.ops import unary_union
from grid import MICRO, ROOT, SMALL, VIA, W

core = json.loads((ROOT / "core/core.json").read_text())

# ---- the one change to the core's copper ----
# The hot-plug line (the one on inner3) loops around the outside of the HDMI vias on its way from the ESD
# part to the divider, which fences the HDMI pairs in on the only layer they can leave on. Its two ends stay as
# they are; the loop between them (x > 18.7) is removed and the two ends are joined again further out.
HPD = next(i for i, t in enumerate(core["traces"]) if t["net"] == "HDMI_HPD_PORT" and t["route"][0]["layer"] == "inner3")
r = core["traces"][HPD]["route"]
assert core["traces"][HPD]["net"] == "HDMI_HPD_PORT"
inside = [i for i, p in enumerate(r) if p["x"] > 18.699]
lo, hi = r[: inside[0]], r[inside[-1] + 1:]
cuts = {HPD: [[(p["x"], p["y"], p["layer"], p["width"]) for p in part] for part in (lo, hi)]}
replaced = dict(drop_traces=[HPD], kept=[dict(net="HDMI_HPD_PORT", route=part) for part in (lo, hi)])

w = board.load("right", cuts)
via_at = {}
for v in core["vias"]:
    via_at.setdefault(v["net"], []).append((v["x"], v["y"]))


def core_via(net, x, y):
    """The core's via of this net nearest to (x, y): the point where the old connector pad was."""
    vx, vy = min(via_at[net], key=lambda q: (q[0] - x) ** 2 + (q[1] - y) ** 2)
    assert abs(vx - x) < 0.4 and abs(vy - y) < 0.4, (net, vx, vy)
    return (None, vx, vy)


# ---- HDMI: four pairs on inner3 from the core's vias to vias in the connector pads ----
HDMI = [("HDMI_TX_D2P", "HDMI_TX_D2N", -6.5, 1, 3), ("HDMI_TX_D1P", "HDMI_TX_D1N", -7.7, 4, 6),
        ("HDMI_TX_D0P", "HDMI_TX_D0N", -8.9, 7, 9), ("HDMI_TX_CLKP", "HDMI_TX_CLKN", -10.1, 10, 12)]
PITCH = 0.3
X_LAUNCH, X_TURN, X_END, X_VIA = 19.05, 27.8, 37.45, 38.5
for p, n, y0, pin_p, pin_n in HDMI:
    yp, yn = pin(w, "J3", pin_p)[2], pin(w, "J3", pin_n)[2]
    y1 = round((yp + yn) / 2, 2)
    centre = [(X_LAUNCH, y0), (X_TURN, y0), (round(X_TURN + (y0 - y1), 2), y1), (X_END, y1)]
    pp, nn = lay_pair(w, "inner3", p, n, centre, PITCH)
    for net, line, y_src, y_pad in ((p, pp, y0 + 0.2, yp), (n, nn, y0 - 0.2, yn)):
        connect(w, net, core_via(net, 18.315, y_src), ("inner3", *line[0]), layers=["inner3"], allow_via=False)
        w.place_via(net, X_VIA, round(y_pad, 2), MICRO)
        connect(w, net, ("inner3", *line[-1]), ("inner3", X_VIA, round(y_pad, 2)), layers=["inner3"], allow_via=False)
    print(f"{p[:-1]}: P {net_length(w, p):.2f} mm, N {net_length(w, n):.2f} mm")

for p, n, *_ in HDMI:
    w.todo[p] = []
    w.todo[n] = []

B = w.G["board"]
zone = box(20.45, B["y0"] + 0.6, B["x1"] - 0.6, B["y1"] - 0.6)
# inner2: the auxiliary 3.3 V (regulator output, switch, hub, Ethernet) and 5 V (USB-C in, USB-A out, regulator input)
R3 = unary_union([box(20.3, -19.3, 25.9, 27.2), box(25.9, -17.0, 29.0, -14.8), box(25.9, -11.5, 29.0, 27.2), box(29.0, 8.6, 49.7, 27.2), box(29.0, 1.2, 31.2, 5.4)])
R5 = box(20.3, -27.2, 49.7, 8.2).difference(R3.buffer(0.4))
# bottom: a 5 V fill from the core's 5 V trunk (its corner at x 19.3, y -13.2) down to vias into the 5 V plane
BRIDGE = unary_union([box(18.95, -13.6, 20.3, -12.8), box(19.95, -24.6, 23.4, -12.8)])
w.claim(BRIDGE.buffer(0.3), ["bottom"], "VCC5V0_SYS")   # keep the bottom free for the 5 V fill

failed = []


def attempt(label, fn, *a, **kw):
    try:
        fn(*a, **kw)
    except (RuntimeError, KeyError) as e:
        failed.append(f"{label}: {e}")
        print("  FAILED", label, e)


T = lambda net, ref, n: take(w, net, ref, n)  # noqa: E731
snap = lambda v: round(round(v / 0.05) * 0.05, 2)  # noqa: E731


def pads(pn, nn, ref, a, b, dx=0.0, dy=0.0, lead=True):
    """One end of a pair at two pads of a part: the coupled run starts dx, dy away from the middle of the pads."""
    A, B = T(pn, ref, a), T(nn, ref, b)
    return (A, B, (snap((A[1] + B[1]) / 2 + dx), snap((A[2] + B[2]) / 2 + dy)), lead)


def vias(pn, nn, ref, a, b, vx, vy, dx, dy):
    """One end of a pair at two chip pads that change layer straight away (a small via just off each pad)."""
    A, B = pad_via(w, pn, ref, a, vx, vy, todo=False), pad_via(w, nn, ref, b, vx, vy, todo=False)
    return (A, B, (snap((A[1] + B[1]) / 2 + dx), snap((A[2] + B[2]) / 2 + dy)), True)


def at_core(pn, nn, x, yp, yn, dx=0.5):
    """One end of a pair at the core's two vias where the old connector pads were."""
    A, B = core_via(pn, x, yp), core_via(nn, x, yn)
    return (A, B, (snap((A[1] + B[1]) / 2 + dx), snap((A[2] + B[2]) / 2)), True)


def pair(p, n, layer, a, b, **kw):
    attempt(f"{p}/{n}", cpair, w, p, n, layer, a, b, **kw)


# ---- PCIe to the Ethernet chip (U17) ----
# The three pairs leave the chip's top-left corner in the order TX, REFCLK, RX but the core's vias want
# REFCLK, RX, TX, so TX changes to inner3 at the chip and passes under the other two.
print("PCIe")
RP, RN, XP, XN, CP, CN = "PCIE20_RXP", "PCIE20_RXN", "PCIE20_TXP_C", "PCIE20_TXN_C", "PCIE20_REFCLKP", "PCIE20_REFCLKN"
for net, k, c in (("ETH_HSOP", 17, "C175"), ("ETH_HSON", 18, "C176")):
    attempt(net, connect, w, net, T(net, "U17", k), T(net, c, 1), layers=["top"], allow_via=False)
pair(CP, CN, "top", pads(CP, CN, "U17", 15, 16, 0, 0.6), at_core(CP, CN, 18.315, 5.7, 5.3), way=[(19.8, 19.65), (19.8, 8.0)])
pair(RP, RN, "top", (T(RP, "C175", 2), T(RN, "C176", 2), (snap(pin(w, "C175", "2")[1] - 0.65), snap((pin(w, "C175", "2")[2] + pin(w, "C176", "2")[2]) / 2)), False),
     at_core(RP, RN, 18.315, 4.5, 4.1))
pair(XP, XN, "inner3", vias(XP, XN, "U17", 13, 14, 0, 0.84, 0, 0.6), at_core(XP, XN, 18.315, 3.3, 2.9), way=[(22.4, 20.6), (22.4, 14.0), (24.3, 9.5), (24.3, 4.5)])

# the two LED pins sit beside the crystal pins: they also leave through vias in their pads
pad_via(w, "ETH_LED0", "U17", 27, 0, -0.15)
pad_via(w, "ETH_LED1", "U17", 26, 0, -0.15)

# ---- the chip's other pins on that corner, while there is still room ----
# pin 23 (3.3 V) sits between two 1.0 V pins, where a via of its own would be cut off from the plane: it borrows the pull-up's
attempt("VCC3V3_AUX pin 23", connect, w, "VCC3V3_AUX", T("VCC3V3_AUX", "U17", 23), pin(w, "R58", "2"), layers=["top"], allow_via=False, width=0.15)
attempt("ETH_ISOLATE", route_rest, w, "ETH_ISOLATE", allow_via=False)
# the clock-request pin is fenced in on top by its neighbours: it leaves through a via in its pad
attempt("CM4_PCIe_CLK_nREQ", connect, w, "CM4_PCIe_CLK_nREQ", pad_via(w, "CM4_PCIe_CLK_nREQ", "U17", 12, 0, 0.15, todo=False),
        list(w.seeds["CM4_PCIe_CLK_nREQ"]), layers=["inner3", "bottom"], via=SMALL, max_nodes=4_000_000)

# ---- USB: core -> switch U11 -> hub U12 or USB-C J4; hub -> the two USB-A ports ----
print("USB")
UP = 0.26   # USB pair pitch (the core uses 0.24)
pair("USB_OTG0_DM", "USB_OTG0_DP", "inner3", vias("USB_OTG0_DM", "USB_OTG0_DP", "U11", 3, 4, -0.5, 0, -0.5, 0),
     at_core("USB_OTG0_DM", "USB_OTG0_DP", 15.605, 6.9, 6.5), pitch=UP)
pair("HUB_UP_DM", "HUB_UP_DP", "top", pads("HUB_UP_DM", "HUB_UP_DP", "U11", 9, 8, 1.2, 0), pads("HUB_UP_DM", "HUB_UP_DP", "U12", 11, 12, 0, 0.8), pitch=UP)
pair("USBC_DM", "USBC_DP", "top", pads("USBC_DM", "USBC_DP", "U11", 7, 6, 1.2, 0), pads("USBC_DM", "USBC_DP", "J4", 21, 20, 0, 0.95), pitch=UP)
pair("USBA1_DM", "USBA1_DP", "top", pads("USBA1_DM", "USBA1_DP", "U12", 7, 8, 0.75, 0), pads("USBA1_DM", "USBA1_DP", "J5", 2, 3, -1.45, 0, lead=False), pitch=UP)
pair("USBA2_DM", "USBA2_DP", "top", pads("USBA2_DM", "USBA2_DP", "U12", 9, 10, 0, 0.8), pads("USBA2_DM", "USBA2_DP", "J5", 6, 7, -1.3, 0, lead=False), pitch=UP)

# ---- Ethernet lines to the jack: pairs 0, 2, 3 on top; pair 1 straddles pair 2 at the jack, so it runs on the bottom ----
print("Ethernet")
M = lambda k: (f"ETH_MDI{k}P", f"ETH_MDI{k}N")  # noqa: E731
pair(*M(1), "bottom", vias(*M(1), "U17", 4, 5, 0.75, 0, 0.5, 0), pads(*M(1), "J6", 18, 21, -2.7, -1.6, lead=False))
pair(*M(0), "top", pads(*M(0), "U17", 1, 2, 0.8, 0), pads(*M(0), "J6", 16, 17, -2.6, 0.05, lead=False))
pair(*M(2), "top", pads(*M(2), "U17", 6, 7, 0.8, 0), pads(*M(2), "J6", 19, 20, -2.6, 0.05, lead=False))
pair(*M(3), "top", pads(*M(3), "U17", 9, 10, 0, 0.85), pads(*M(3), "J6", 22, 25, -2.6, 0.05, lead=False))

for net in ("USBC_DM", "USBC_DP", "USBA1_DM", "USBA1_DP", "USBA2_DM", "USBA2_DP"):
    attempt(net, route_rest, w, net, via=SMALL)

# ---- HDMI's slow lines: their core vias sit in a tight spot at the corner of the 5 V trunk, so they go first ----
for net in ("HDMI_SCL_PORT", "HDMI_SDA_PORT", "HDMI_CEC_PORT"):
    attempt(net, route_rest, w, net, via=SMALL, max_nodes=4_000_000)

# ---- core nets that met only on a pad of the removed connector, and the hot-plug line cut above ----
attempt("HDMI_HPD_PORT", connect, w, "HDMI_HPD_PORT", ("inner3", lo[-1]["x"], lo[-1]["y"]), ("inner3", hi[0]["x"], hi[0]["y"]), via=SMALL)
for net in w.pieces:
    attempt(net, join_core, w, net, via=SMALL)

# ---- power pins of the Ethernet chip: a via in each pad; the 1.0 V rail joins its capacitors on the bottom ----
print("power")
OUT = {**{k: (0.15, 0) for k in range(1, 9)}, **{k: (0, 0.15) for k in range(9, 17)}, **{k: (-0.15, 0) for k in range(17, 25)}, **{k: (0, -0.15) for k in range(25, 33)}}
for k in (3, 8, 22, 24, 30):
    pad_via(w, "VDD10_ETH", "U17", k, *OUT[k])
OUT[22] = OUT[24] = (0.15, 0)   # 1.0 V vias at the inner ends, clear of the 3.3 V via between them
OUT[11] = (0, -0.15)   # at the inner end of the pad, so the pin next to it can leave
for k in (11, 32):
    pad_via(w, "VCC3V3_AUX", "U17", k, *OUT[k])
attempt("VDD10_ETH", route_rest, w, "VDD10_ETH", width=0.25, layers=["bottom"], allow_via=False)
ex, ey = pin(w, "U17", 33)[1:]
T("GND", "U17", 33)
ok = w.via_ok(("GND",), VIA)
n_ep = 0
for dx in (0, -0.9, 0.9):
    for dy in (-0.8, 0, 0.8):
        x, y = snap(ex + dx), snap(ey + dy)
        if n_ep < 4 and ok[w.iy(y), w.ix(x)]:
            w.place_via("GND", x, y, VIA)
            ok = w.via_ok(("GND",), VIA)
            n_ep += 1
print(f"  {n_ep} ground vias under the Ethernet chip")

# ---- plane nets: each remaining pad gets a via into its plane ----
print("plane vias")
B = w.G["board"]
zone = box(20.45, B["y0"] + 0.6, B["x1"] - 0.6, B["y1"] - 0.6)
PLANE = {"GND": zone, "VCC5V0_SYS": R5, "VCC3V3_AUX": R3}
for net in ("VCC3V3_AUX", "VCC5V0_SYS", "GND"):
    attempt(net, drop, w, net, w.region_mask(PLANE[net].intersection(zone).buffer(-0.3)), 0.25)


def stitch(net, area, n, step=0.9):
    """Up to n more vias of a plane net inside area, wherever one fits."""
    x0, y0, x1, y1 = area.bounds
    made, y = 0, y0 + 0.3
    while y < y1 and made < n:
        x = x0 + 0.3
        while x < x1 and made < n:
            ok = w.via_ok((net,), VIA)
            if area.contains(Point(x, y)) and ok[w.iy(y), w.ix(x)]:
                w.place_via(net, snap(x), snap(y), VIA)
                made += 1
            x += step
        y += step
    return made


for k, net in ((4, "VCC3V3_AUX"), (2, "VCC3V3_AUX"), (3, "VCC5V0_SYS"), (1, "GND")):
    print(f"  regulator pin {k}: {stitch(net, w.pads[('U10', f'pin{k}')]['shape'].buffer(-0.3).intersection(PLANE[net]), 3)} more vias")
print("  5 V bridge vias:", stitch("VCC5V0_SYS", BRIDGE.intersection(R5.buffer(-0.4)), 8))

# ---- everything else ----
print("other signals")
for net in ("ETH_XI", "ETH_XO", "HUB_XI", "HUB_XO"):
    attempt(net, route_rest, w, net, allow_via=False)
WIDE = {"VBUS_A1": 0.4, "VBUS_A2": 0.4, "HDMI_5V": 0.25}
for net in sorted(w.todo, key=lambda n: (n in WIDE, len(w.todo[n]))):
    if net in PLANE or not w.todo[net]:
        continue
    attempt(net, route_rest, w, net, width=WIDE.get(net, W), via=VIA if net in WIDE else SMALL, max_nodes=4_000_000)

print(len(failed), "failed")
for f in failed:
    print("  ", f)
rings = lambda g: [list(q.exterior.coords) for q in getattr(g, "geoms", [g])]  # noqa: E731
replaced["planes"] = dict(R3=rings(R3), R5=rings(R5), bridge=rings(BRIDGE))
save(w, "right", replaced)
if failed:
    from common import debug_map
    debug_map(w, ["HDMI_SCL_PORT", "HDMI_SDA_PORT"], (16.5, -16, 24.5, -8), str(ROOT / "work/dbg.png"))
