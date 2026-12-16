# RK3566 mini PC

A 93 × 55 mm, 6-layer single-board computer: Rockchip RK3566, 2 GB LPDDR4X, 8 GB eMMC, with real ports on the
board edge. It is built on the routed core of the
[RK3566 LPDDR4X module](https://tscircuit.com/abse/rk3566-lpddr4-module) (v0.1.44): the SoC, RAM, eMMC, PMIC and
all their copper are kept exactly as they are, the two board-to-board connectors are removed, and the signals that
used to end on them are wired to ports.

| Port | Notes |
|---|---|
| USB-C | 5 V power in (two 5.1 kΩ CC resistors, no PD) and USB 2.0 data (device / OTG) |
| 2 × USB-A | USB 2.0 host through a CH334P hub, each port with its own current-limited switch |
| HDMI | full-size type A, ESD diodes on every line |
| Gigabit Ethernet | RTL8111H on the SoC's PCIe lane, RJ45 with magnetics |
| microSD | push-push socket, switched card power |
| 40-pin header | Raspberry Pi pin order, see below |
| Buttons, LEDs | reset, boot (maskrom), USB host/device switch, power and activity LEDs |

A slide switch picks whether the SoC's single USB 2.0 OTG port goes to the USB-C socket or to the hub.

## 40-pin header

Power and ground pins are all there (3.3 V from a regulator of its own, 5 V, 8 × GND). 17 of the 28 signal pins
are wired. These 11 are not connected:

| Pin | Pi name | | Pin | Pi name |
|---|---|---|---|---|
| 3 | GPIO2 (SDA1) | | 19 | GPIO10 (MOSI) |
| 5 | GPIO3 (SCL1) | | 23 | GPIO11 (SCLK) |
| 7 | GPIO4 | | 29 | GPIO5 |
| 11 | GPIO17 | | 31 | GPIO6 |
| 13 | GPIO27 | | 35 | GPIO19 |
| 15 | GPIO22 | | | |

Their lines end deep inside the module core, behind the row of vias that the removed connector's outer pin row
left at the core's edge. Only a few lines fit through the gaps in that row, and the microSD lines and the buttons
come first. Wiring them all means laying the copper of that strip of the core again. The list is found by
`design/route/left.py` and kept in `design/header-nc.json`.

## What changed in the module core

`python3 tools/core_diff.py` compares the core with the published board: 1761 of 1769 traces and 1384 of 1399 vias
are identical, all DDR and eMMC copper among them. Left out (`design/core-removals.json`):

- dead ends of two lines no part uses any more (nEXTRST, Camera_GPIO), with their vias
- nine ground vias that sat between the removed connector's pads
- the top-layer run of the power LED line, laid again around the header's way out
- the last piece of the HDMI hot-plug line, cut and joined to the new HDMI socket

The ground and power planes are extended over the new board area.

## Build and check

```bash
npm install
```

```bash
npm run build
```

The board is generated from data:

| Step | Command |
|---|---|
| module core from the published board | `python3 tools/import_core.py` |
| netlist and placement of the added parts | `python3 design/minipc.py && python3 design/place.py` |
| routing of the added nets (core frozen) | `python3 design/route/right.py`, `python3 design/route/left.py` |
| planes | `python3 tools/planes.py` |
| data for tscircuit | `python3 tools/gen_data.py` |
| checks on the data (seconds) | `python3 tools/check.py --fast` |
| checks on the built board | `python3 tools/check.py` |
| signal simulations | `python3 sim/export.py && python3 sim/run.py` |

`tools/check.py` measures exact geometry against JLCPCB's rules: copper clearance, hole to copper, hole to hole,
copper to edge, and that every net is one piece and no two nets touch.

## Signal simulations

`sim/run.py` drives every fast link over the board's real copper at three I/O corners and measures the eye against
the interface's mask (limits and sources in `sim/SOURCES.md`). Worst-case margins:

| Interface | Result | Worst margin |
|---|---|---|
| LPDDR4X 3120 MT/s (DQ, DQS, CA, CK) | pass | 17 mV (DQ) |
| eMMC HS400 | pass | 161 mV |
| HDMI 2.0, 5.94 Gb/s | pass | 33 mV |
| HDMI 1.4, 3.4 Gb/s, SoC source termination on | pass | 29 mV |
| HDMI 1.4, 3.4 Gb/s, source termination off | fail | −98 mV |
| PCIe 2.0 to and from the Ethernet chip | pass | 87 mV |
| PCIe reference clock | pass | 911 mV |
| USB 2.0 high speed: SoC to USB-C, SoC to hub, hub to USB-A | pass | 64 mV |
| microSD SDR104, 208 MHz | pass | 66 mV |

HDMI at 1.4 rates needs the SoC's transmitter source termination switched on (a driver setting), as on the module.
Ethernet's four pairs to the jack are 4 to 9 mm long with up to 2.6 mm difference inside a pair (about 17 ps,
against an 8 ns symbol).

## Known notes

- The USB-C socket's own footprint has two locating pegs 0.17 mm from its shell pads (the part's recommended
  footprint).
- 16 via holes of the module core sit at exactly 0.200 mm from other copper, JLCPCB's limit, as on the module.
