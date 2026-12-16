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

All 40 pins are wired, in the Raspberry Pi's order: 3.3 V from a regulator of its own, 5 V, 8 × GND and all 28
signal pins (GPIO2–27, ID_SD/ID_SC).

## Left side layout

The header sits along the west edge, the microSD socket on the south edge (the card goes in from the south, the
socket's shell 0.1 mm inside the board edge), the reset and boot buttons and the activity LED in the north. The
17 mm between the core and the header is where the header's lines, which leave the core side by side in a 9 mm
window, spread out to their pins.

## What changed in the module core

`python3 tools/core_diff.py` compares the core with the published board: 1703 of 1769 traces and 1335 of 1399 vias
are identical. All 191 DDR and eMMC traces are among them, and no copper of a high-speed pair (HDMI, PCIe, USB,
MIPI) is touched. What changed:

- **The old connector strip.** Every line that ended on the removed connector's pads (header GPIOs, microSD,
  buttons, LEDs, and a few lines no part uses now) is cut back to where it enters the strip at the core's west edge
  (x = −14.45 mm). Its stubs and vias in the strip are removed, and the line is laid again from there with 0.25 mm
  micro vias. The 16 ground vias that sat on the connector's ground pads go too. `design/route/left.py`,
  `design/route/strip.py`.
- Dead ends of two lines no part uses any more (nEXTRST, Camera_GPIO), with their vias
  (`design/core-removals.json`).
- The last piece of the HDMI hot-plug line, cut and joined to the new HDMI socket.

The ground and power planes are extended over the new board area, and the core's planes get clearance holes where
the new vias pass through them.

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

Before publishing, `tools/fix-pnp.ts` checks every placed part's rotation against its JLCPCB footprint and writes the
pin-1 data the pick-and-place export needs (`CIRCUIT=index.circuit.json CPL=cpl.csv bun tools/fix-pnp.ts`, with
`@tscircuit/eval`, `@tscircuit/circuit-json-util`, `circuit-json` and `circuit-json-to-pnp-csv` installed; exits 1 if
any part is left unverified). It finds pin 1 by name, by quadrant, or for connectors whose pins have no number, by
the quarter turn that lays our pads onto JLCPCB's. Test points TP1–TP11 are bare pads marked `doNotPlace`, so they
stay out of the BOM and pick-and-place file.

Publishing to tscircuit.com uses the prebuilt board, so the site does not build it again: copy `index.circuit.json`
(after `fix-pnp.ts`) to `dist/index/circuit.json` and run `tsci push index.tsx --include-dist` with a tsci CLI recent
enough to record the uploaded dist as the build (it prints "Using uploaded dist as the build, skipping cloud build").
The upload holds only what the board build needs: `index.tsx`, `source/`, `board-data/`, `imports/`, the config files
and the dist. Fabrication files are generated from the site.

`python3 tools/jlc_stock.py [boards]` checks stock and price of every part on JLCPCB's public parts search (no
account needed) and lists any part with too little stock for that many boards.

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
| microSD SDR104, 208 MHz | pass | 70 mV |

HDMI at 1.4 rates needs the SoC's transmitter source termination switched on (a driver setting), as on the module.
Ethernet's four pairs to the jack are 4 to 9 mm long with up to 2.6 mm difference inside a pair (about 17 ps,
against an 8 ns symbol).

## Known notes

- tscircuit reports three courtyard overlaps among the added parts (R49/D9, C184/C185, microSD J7/header J8). Pads
  keep 0.3 mm or more, copper spacing passes the checks, and the bodies do not touch (J7's shell is 1.4 mm from
  the header's housing).
- `design/route/right.py`, run from scratch, does not find a route for HDMI_5V. The same happens on the first
  commit; the routed copper in `ext/right.json` is complete and passes every check.
- Three ball-grid parts keep the module's pads, which are under JLCPCB's 0.25 mm minimum: the SoC U1 (0.22 mm), the
  eMMC U6 (0.24 mm) and the SYR837 regulator U4 (0.208 mm). At 0.25 mm in the files, about 135 fan-out via holes
  would come under 0.2 mm from a pad and 23 tracks to 0.085 mm, so the pads stay as designed. JLCPCB enlarges them
  on request at order time (their "Suggestion 1"), and the order note accepts those spacings.
- The USB-C socket's own footprint has two locating pegs 0.17 mm from its shell pads (the part's recommended
  footprint).
- 16 via holes of the module core sit at exactly 0.200 mm from other copper, JLCPCB's limit, as on the module.
