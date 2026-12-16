"""Placement of the mini PC: the core parts stay where the module has them, the new parts go around the core.

Positions below are in board coordinates (the core's centre is 0,0; the core spans x -20..20, y -27.5..27.5).
Writes source/design/placement.json in the placement frame of index.tsx (board + (16.5, -24)).
Usage: python3 design/place.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRAME = (16.5, -24.0)
BOARD = dict(x0=-43.0, x1=50.0, y0=-27.5, y1=27.5)
# mounting holes: the module's four stay, two more hold the left end
HOLES = [(-16.5, 24), (16.5, 24), (-16.5, -24), (16.5, -24), (-34.6, 24.2), (-35.0, -8.6)]

core = json.loads((ROOT / "design/core-placement.json").read_text())
eco = json.loads((ROOT / "design/eco-placement.json").read_text())
netlist = json.loads((ROOT / "source/design/netlist.json").read_text())
new_refs = json.loads((ROOT / "design/new-refs.json").read_text())

P = {}


def at(ref, x, y, rot=0, layer="top"):
    assert ref not in P, ref
    P[ref] = dict(x=x, y=y, rot=rot, layer=layer)


# ---- right edge, bottom to top: HDMI, dual USB-A, Ethernet ----
at("J3", 42.2, -18.6, 90)      # HDMI: pads at x 39.47, pin 1 (D2+) at the top like the core's pair order
at("J5", 38.9, -1.3, 90)       # dual USB-A: pin rows at x 36.45 and 39.05
at("J6", 37.55, 17.3, 270)     # RJ45 with magnetics: pin rows at x 30.61 and 33.15
# ---- bottom edge: USB-C power and device port ----
at("J4", 31.0, -22.8, 0)
at("R51", 29.75, -18.5, 90)    # CC1, above its pin
at("R52", 32.75, -18.5, 90)    # CC2
at("U9", 31.25, -16.6, 0, "bottom")   # USB-C ESD, under the data pins
at("D10", 22.7, -25.2, 0)      # 5 V TVS
at("C159", 21.9, -20.4, 0)
at("C160", 21.9, -22.5, 0)
at("C161", 24.6, -20.4, 0)
at("U10", 24.8, -15.9, 0)      # 3.3 V LDO for the new parts
at("C162", 28.0, -11.65, 0)
at("C163", 27.9, -15.2, 90, "bottom")
at("C164", 26.2, -15.2, 90, "bottom")
# ---- HDMI 5 V (bottom side, at pin 18) ----
at("D11", 38.7, -22.6, 0, "bottom")
at("C174", 38.7, -24.0, 0, "bottom")
# ---- USB: switch (core <-> hub or USB-C), hub; port power and ESD on the bottom side at the USB-A pins ----
at("U11", 24.3, 6.9, 270)
at("C165", 22.2, 9.3, 0)
at("R53", 24.4, 9.3, 0)
at("R54", 22.1, 4.5, 0)
at("SW1", 24.05, -0.15, 0)
at("U12", 31.85, 3.2, 0)
at("Y3", 31.9, -0.6, 0)
at("C166", 29.3, 4.2, 90)
at("C167", 29.3, 2.2, 90)
at("U13", 32.6, -4.0, 0, "bottom")
at("R55", 30.3, -3.0, 90, "bottom")
at("C168", 32.6, -6.8, 0, "bottom")
at("C169", 32.6, -1.0, 0, "bottom")
at("C170", 30.3, -5.0, 90, "bottom")
at("U14", 32.6, 2.2, 0, "bottom")
at("U15", 42.4, -3.6, 0, "bottom")
at("R56", 44.7, -2.6, 90, "bottom")
at("C171", 45.4, -6.9, 0, "bottom")
at("C172", 42.4, -0.6, 0, "bottom")
at("C173", 44.7, -4.6, 90, "bottom")
at("U16", 45.6, 2.4, 0, "bottom")
# ---- Ethernet ----
at("U17", 25.3, 17.0, 180)
at("Y4", 25, 12.2, 0)
at("C177", 22.3, 12.7, 90)
at("C178", 27.7, 12.7, 90)
at("C175", 21.7, 18.6, 180)      # PCIe RX coupling
at("C176", 21.7, 17.8, 180)
at("R57", 28.2, 20.8, 90)
at("R58", 22.15, 15.2, 90)     # ISOLATE pull-up, in the pocket left of the chip
at("C184", 27.8, 22.6, 0)
at("C185", 26.6, 21.2, 90)
at("C186", 27.8, 25.1, 0)
at("C187", 26.2, 23.9, 0)
at("C188", 29.2, 10.3, 90, "bottom")
at("R59", 46.6, 11.9, 90, "bottom")
at("R60", 46.6, 22.7, 90, "bottom")
# ---- left: 40-pin header along the west edge, microSD on the south edge (card goes in from the south), buttons and
# the activity LED in the north. The 17 mm between the core and the header is the room in which the header's lines,
# which leave the core side by side in a 9 mm window, spread out to the pins.
at("J8", -40.2, 0.0, 90)
at("J7", -28.9, -18.0, 0)         # signal pads on its north side; the shell's front stays 0.1 mm inside the edge
at("U18", -27.7, -7.5, 0)         # card power switch, north of the card's pads
at("R61", -29.9, -6.9, 90)
at("C189", -27.7, -10.3, 0)
at("C190", -25.0, -8.5, 90)
at("C191", -31.5, -6.9, 90)
at("SW2", -25.5, 23.5, 0)
at("SW3", -25.5, 17.5, 0)
at("D12", -33.5, 19.0, 0)
at("R62", -30.5, 19.0, 0)
# 3.3 V regulator for this side, on the bottom
at("U19", -30.0, 12.0, 180, "bottom")
at("C192", -24.8, 9.4, 90, "bottom")
at("C193", -24.8, 12.4, 90, "bottom")
at("C194", -24.8, 14.95, 90, "bottom")

# the Ethernet chip's five 1.0 V capacitors sit on the bottom side under the chip
for ref, (x, y, rot) in {"C179": (24.2, 18.2, 180), "C180": (24.2, 17.0, 180), "C181": (24.2, 15.8, 180), "C182": (26.5, 18.2, 0), "C183": (26.5, 15.8, 0)}.items():
    at(ref, x, y, rot, "bottom")   # the 1.0 V pad of each towards the chip's pins

missing = [r for r in new_refs if r not in P and r not in eco]
assert not missing, missing
out = {}
for ref, v in core.items():
    if ref in ("J1", "J2"):
        continue
    out[ref] = v
for ref, v in {**eco, **P}.items():
    out[ref] = dict(x=round(v["x"] + FRAME[0], 4), y=round(v["y"] + FRAME[1], 4), rot=v["rot"], layer=v["layer"])
refs = {c["ref"] for c in netlist["components"]}
assert refs <= set(out), sorted(refs - set(out))
(ROOT / "source/design/placement.json").write_text(json.dumps(out, indent=1) + "\n")
(ROOT / "source/design/board.json").write_text(json.dumps(dict(outline=BOARD, holes=[dict(x=x, y=y, d=2.7) for x, y in HOLES], frame=FRAME), indent=1) + "\n")
print(len(out), "parts placed;", len(P), "new")
