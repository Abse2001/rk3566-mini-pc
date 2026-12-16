"""Mini PC design data: the frozen RK3566 core plus the new port circuits.

Reads the core netlist/placement (the published module, CM4 connectors removed) and writes source/design/*.json and
board-data/ports.json for index.tsx. Placement of the new parts is in design/placement_new.py.
Run: python3 design/minipc.py"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
core = json.loads((ROOT / "design/core-netlist.json").read_text())
core_place = json.loads((ROOT / "design/core-placement.json").read_text())

components = [c for c in core["components"] if c["role"] != "DF40_HEADER"]
counters = {}
for c in components:
    m = re.match(r"([A-Z]+)(\d+)", c["ref"])
    counters[m.group(1)] = max(counters.get(m.group(1), 0), int(m.group(2)))
counters["J"] = 2
counters["TP"] = 0
new_refs = []


def part(prefix, role, pins, value="", ref=None, group="minipc"):
    """Adds a part; pins maps pin number (or label) to net name. Unlisted pins stay unconnected."""
    if ref is None:
        counters[prefix] = counters.get(prefix, 0) + 1
        ref = f"{prefix}{counters[prefix]}"
    components.append(dict(ref=ref, role=role, value=value, pins={str(k): v for k, v in pins.items()}, group=group))
    new_refs.append(ref)
    return ref


def R(a, b, role, value, group="minipc"):
    return part("R", role, {1: a, 2: b}, value, group=group)


def C(a, role, value, b="GND", group="minipc"):
    return part("C", role, {1: a, 2: b}, value, group=group)


V5, V33, GND = "VCC5V0_SYS", "VCC3V3_AUX", "GND"
V33H = "VCC3V3_HDR"   # left side: header, microSD, LED

# ---- additions made to the module after its first release (test points, power LED): part of the frozen core ----
for i, net in enumerate(["VCC5V0_SYS", "GND", "VCC_DDR", "GND", "VDD_NPU", "VCC_3V3", "VDD_CPU", "VDD_LOGIC", "VCC0V6_DDR", "VCC_1V8", "VCC3V3_SYS"]):
    part("TP", "TESTPOINT", {1: net}, group="core")
part("R", "R_1K", {1: "VCC_3V3", 2: "LED_PWR_A"}, "1k", ref="R49", group="core")
part("D", "LED_RED", {1: "LED_PWR_A", 2: GND}, ref="D9", group="core")
part("R", "R_1K", {1: "CM4_PI_LED_nPWR", 2: GND}, "1k", ref="R50", group="core")
counters["R"] = 50
counters["D"] = 9

# ---- USB-C: 5 V input (no power negotiation: 5.1 k on each CC pin) and the flashing port ----
part("J", "USB_C", {13: GND, 14: GND, 27: GND, 28: GND, 15: GND, 26: GND, 16: V5, 25: V5, 18: "USBC_CC1", 24: "USBC_CC2",
                    20: "USBC_DP", 22: "USBC_DP", 21: "USBC_DM", 19: "USBC_DM"}, ref="J4", group="usbc")
R("USBC_CC1", GND, "R_5K1", "5.1k", "usbc")
R("USBC_CC2", GND, "R_5K1", "5.1k", "usbc")
part("D", "TVS_5V", {1: V5, 2: GND}, "SMF5.0A", group="usbc")
C(V5, "C_22U_0805_25V", "22uF", group="usbc")
C(V5, "C_22U_0805_25V", "22uF", group="usbc")
C(V5, "C_100N_0402", "100nF", group="usbc")
part("U", "ESD_USB", {1: "USBC_DP", 6: "USBC_DP", 3: "USBC_DM", 4: "USBC_DM", 5: V5, 2: GND}, "USBLC6-2SC6", group="usbc")

# ---- 3.3 V for the new chips (Ethernet, hub, USB switch) ----
part("U", "LDO_3V3", {1: GND, 2: V33, 4: V33, 3: V5}, "AMS1117-3.3", group="ldo")
C(V5, "C_10U_0603_25V", "10uF", group="ldo")
C(V33, "C_22U_0603", "22uF", group="ldo")
C(V33, "C_100N_0402", "100nF", group="ldo")

# ---- USB: the SoC's one USB 2.0 port goes to the USB-C socket (flashing / device) or to the hub (two USB-A) ----
# FSUSB42: Sel low = HSD1 (USB-C), Sel high = HSD2 (hub). SW3 grounds either Sel (USB-C/device) or the SoC's ID pin (host).
# The two switch channels are identical, so D- uses the "+" channel (3 -> 7/9) and D+ the "-" channel (4 -> 6/8):
# with the part turned to face the core, that keeps every pair uncrossed.
part("U", "USB_MUX", {1: V33, 2: "USB_SEL", 3: "USB_OTG0_DM", 4: "USB_OTG0_DP", 5: GND, 6: "USBC_DP", 7: "USBC_DM",
                      8: "HUB_UP_DP", 9: "HUB_UP_DM", 10: GND}, "FSUSB42MUX", group="usbmux")
C(V33, "C_100N_0402", "100nF", group="usbmux")
R("USB_SEL", V33, "R_10K", "10k", "usbmux")
R("USB_OTG0_ID", "USB_ID_SW", "R_100R", "100R", "usbmux")
# top-actuated DPDT slide switch, one pole used: common (2) to ground, 1 = host (grounds the ID pin), 3 = USB-C device
part("SW", "SLIDE_SW", {1: "USB_ID_SW", 2: GND, 3: "USB_SEL"}, "MST22D18G2_125", group="usbmux")
part("U", "USB_HUB", {1: "HUB_XO", 2: "HUB_XI", 7: "USBA1_DM", 8: "USBA1_DP", 9: "USBA2_DM", 10: "USBA2_DP", 11: "HUB_UP_DM",
                      12: "HUB_UP_DP", 15: V33, 16: V33, 17: GND}, "CH334P", group="hub")
part("Y", "XTAL_12M", {1: "HUB_XO", 3: "HUB_XI", 2: GND, 4: GND}, "12MHz", group="hub")
C(V33, "C_4U7_0402", "4.7uF", group="hub")
C(V33, "C_100N_0402", "100nF", group="hub")
for n in (1, 2):
    part("U", "LOAD_SW", {5: V5, 4: V5, 2: GND, 3: f"USBA{n}_ISET", 1: f"VBUS_A{n}"}, "SY6280AAC", group=f"usba{n}")
    R(f"USBA{n}_ISET", GND, "R_6K8", "6.8k", f"usba{n}")
    C(V5, "C_10U_0603_25V", "10uF", group=f"usba{n}")
    C(f"VBUS_A{n}", "C_22U_0805_25V", "22uF", group=f"usba{n}")
    C(f"VBUS_A{n}", "C_100N_0402", "100nF", group=f"usba{n}")
    part("U", "ESD_USB", {1: f"USBA{n}_DP", 6: f"USBA{n}_DP", 3: f"USBA{n}_DM", 4: f"USBA{n}_DM", 5: f"VBUS_A{n}", 2: GND}, "USBLC6-2SC6", group=f"usba{n}")
part("J", "USB_A2", {1: "VBUS_A1", 2: "USBA1_DM", 3: "USBA1_DP", 4: GND, 5: "VBUS_A2", 6: "USBA2_DM", 7: "USBA2_DP", 8: GND,
                     9: GND, 10: GND, 11: GND, 12: GND}, ref="J5", group="usba")

# ---- HDMI: the module already has the level shifters, pull-ups and ESD parts; only the socket and its 5 V are new ----
part("J", "HDMI_A", {21: GND, 22: GND, 23: GND, 1: "HDMI_TX_D2P", 3: "HDMI_TX_D2N", 4: "HDMI_TX_D1P", 6: "HDMI_TX_D1N", 7: "HDMI_TX_D0P", 9: "HDMI_TX_D0N",
                     10: "HDMI_TX_CLKP", 12: "HDMI_TX_CLKN", 2: GND, 5: GND, 8: GND, 11: GND, 17: GND, 20: GND,
                     13: "HDMI_CEC_PORT", 15: "HDMI_SCL_PORT", 16: "HDMI_SDA_PORT", 18: "HDMI_5V", 19: "HDMI_HPD_PORT"}, ref="J3", group="hdmi")
part("D", "SCHOTTKY", {1: V5, 2: "HDMI_5V"}, "B5819WS", group="hdmi")
C("HDMI_5V", "C_100N_0402", "100nF", group="hdmi")

# ---- Gigabit Ethernet: RTL8111H on the PCIe lane ----
part("U", "ETH_PHY", {1: "ETH_MDI0P", 2: "ETH_MDI0N", 4: "ETH_MDI1P", 5: "ETH_MDI1N", 6: "ETH_MDI2P", 7: "ETH_MDI2N", 9: "ETH_MDI3P", 10: "ETH_MDI3N",
                      3: "VDD10_ETH", 8: "VDD10_ETH", 30: "VDD10_ETH", 22: "VDD10_ETH", 24: "VDD10_ETH", 11: V33, 32: V33, 23: V33,
                      12: "CM4_PCIe_CLK_nREQ", 13: "PCIE20_TXP_C", 14: "PCIE20_TXN_C", 15: "PCIE20_REFCLKP", 16: "PCIE20_REFCLKN",
                      17: "ETH_HSOP", 18: "ETH_HSON", 19: "CM4_PCIe_nRST", 20: "ETH_ISOLATE", 26: "ETH_LED1", 27: "ETH_LED0",
                      28: "ETH_XI", 29: "ETH_XO", 31: "ETH_RSET", 33: GND}, "RTL8111H-CG", group="eth")
C("ETH_HSOP", "C_100N_0201", "100nF", "PCIE20_RXP", group="eth")
C("ETH_HSON", "C_100N_0201", "100nF", "PCIE20_RXN", group="eth")
R("ETH_RSET", GND, "R_2K49_1%", "2.49k", "eth")
R("ETH_ISOLATE", V33, "R_1K", "1k", "eth")
part("Y", "XTAL_25M", {1: "ETH_XI", 3: "ETH_XO", 2: GND, 4: GND}, "25MHz", group="eth")
C("ETH_XI", "C_18P", "18pF", group="eth")
C("ETH_XO", "C_18P", "18pF", group="eth")
C("VDD10_ETH", "C_4U7_0402", "4.7uF", group="eth")
for _ in range(4):
    C("VDD10_ETH", "C_100N_0402", "100nF", group="eth")
C(V33, "C_4U7_0402", "4.7uF", group="eth")
for _ in range(3):
    C(V33, "C_100N_0402", "100nF", group="eth")
# HR911130A (footprint pin = datasheet pin): P1 15 centre tap, P2/P3 16/17 pair 0, P4/P7 18/21 pair 1, P5/P6 19/20 pair 2,
# P8/P9 22/25 pair 3, P10 26 cable-side termination; 11/12 green LED anode/cathode, 14/13 yellow LED anode/cathode
part("J", "RJ45_MAG", {16: "ETH_MDI0P", 17: "ETH_MDI0N", 18: "ETH_MDI1P", 21: "ETH_MDI1N", 19: "ETH_MDI2P", 20: "ETH_MDI2N", 22: "ETH_MDI3P", 25: "ETH_MDI3N",
                       15: "ETH_CT", 26: GND, 23: GND, 24: GND, 11: "ETH_LEDG_A", 12: "ETH_LED0", 14: "ETH_LEDY_A", 13: "ETH_LED1"}, ref="J6", group="rj45")
C("ETH_CT", "C_100N_0402", "100nF", group="rj45")
R("ETH_LEDG_A", V33, "R_510R", "510R", "rj45")
R("ETH_LEDY_A", V33, "R_510R", "510R", "rj45")

# ---- microSD ----
part("J", "SD_SLOT", {1: "CM4_SD_DAT2", 2: "CM4_SD_DAT3", 3: "CM4_SD_CMD", 4: "VCC_SD", 5: "CM4_SD_CLK", 6: GND, 7: "CM4_SD_DAT0", 8: "CM4_SD_DAT1",
                      10: GND, 11: GND, 12: GND, 13: GND}, ref="J7", group="sd")
part("U", "LOAD_SW", {5: V33H, 4: "SD_PWR_ON", 2: GND, 3: "SD_ISET", 1: "VCC_SD"}, "SY6280AAC", group="sd")
R("SD_ISET", GND, "R_6K8", "6.8k", "sd")
C(V33H, "C_10U_0603", "10uF", group="sd")
C("VCC_SD", "C_10U_0603", "10uF", group="sd")
C("VCC_SD", "C_100N_0402", "100nF", group="sd")

# ---- 40-pin header, Raspberry Pi pin order ----
HDR = {1: V33H, 2: V5, 3: "CM4_GPIO2", 4: V5, 5: "CM4_GPIO3", 6: GND, 7: "CM4_GPIO4", 8: "CM4_GPIO14", 9: GND, 10: "CM4_GPIO15",
       11: "CM4_GPIO17", 12: "CM4_GPIO18", 13: "CM4_GPIO27", 14: GND, 15: "CM4_GPIO22", 16: "CM4_GPIO23", 17: V33H, 18: "CM4_GPIO24",
       19: "CM4_GPIO10", 20: GND, 21: "CM4_GPIO9", 22: "CM4_GPIO25", 23: "CM4_GPIO11", 24: "CM4_GPIO8", 25: GND, 26: "CM4_GPIO7",
       27: "CM4_ID_SD", 28: "CM4_ID_SC", 29: "CM4_GPIO5", 30: GND, 31: "CM4_GPIO6", 32: "CM4_GPIO12", 33: "CM4_GPIO13", 34: GND,
       35: "CM4_GPIO19", 36: "CM4_GPIO16", 37: "CM4_GPIO26", 38: "CM4_GPIO20", 39: GND, 40: "CM4_GPIO21"}
# Pins whose line cannot leave the frozen core stay unconnected. design/route/left.py finds them and keeps the list;
# delete the file and run it again to have every pin tried anew.
_nc = Path(__file__).with_name("header-nc.json")
HDR_NC = set(json.loads(_nc.read_text())) if _nc.exists() else set()
part("J", "HDR_2X20", {k: v for k, v in HDR.items() if v not in HDR_NC}, ref="J8", group="header")

# ---- buttons and LED. Tact switch: only the diagonal pins 1 and 4 are used (they are never on the same contact) ----
part("SW", "BUTTON", {1: "RESETn", 4: GND}, "RESET", group="ui")
part("SW", "BUTTON", {1: "CM4_nRPIBOOT", 4: GND}, "MASKROM", group="ui")
part("D", "LED_GREEN", {2: "LED_ACT_A", 1: "CM4_Pi_nLED_Activity"}, "green", group="ui")
R(V33H, "LED_ACT_A", "R_1K", "1k", "ui")

# ---- 3.3 V for the header, the microSD card and the LED: its own regulator from 5 V. The module's 3.3 V rail
# cannot leave the core on this side without moving core copper, and the header should not load that rail anyway.
part("U", "LDO_3V3", {1: GND, 2: V33H, 4: V33H, 3: V5}, "AMS1117-3.3", group="ldo-left")
C(V5, "C_10U_0603", "10uF", group="ldo-left")
C(V33H, "C_22U_0603", "22uF", group="ldo-left")
C(V33H, "C_100N_0402", "100nF", group="ldo-left")

netlist = dict(components=components)
nets = {}
for c in components:
    for pin, net in c["pins"].items():
        if net:
            nets.setdefault(net, []).append(f"{c['ref']}.{pin}")
netlist["nets"] = nets
(ROOT / "source/design/netlist.json").write_text(json.dumps(netlist, indent=1) + "\n")
(ROOT / "design/new-refs.json").write_text(json.dumps(new_refs) + "\n")
single = sorted(n for n, pins in nets.items() if len(pins) < 2)
print(f"{len(components)} parts ({len(new_refs)} added), {len(nets)} nets; single-pin nets: {single}")
