"""Shows that the module's copper is the published board's copper: every kept trace and via is identical to the
published one, and lists the ones that were taken out or cut back. Usage: python3 tools/core_diff.py"""
import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
pub = json.loads((ROOT / "work/core-pristine.json").read_text())
core = json.loads((ROOT / "core/core.json").read_text())
ext = json.loads((ROOT / "ext/copper.json").read_text())
key = lambda t: json.dumps(t, sort_keys=True)

drop_t = set(ext.get("drop_traces", []))
gone_xy = {(round(x, 4), round(y, 4)) for x, y in ext.get("drop_vias", [])}
drop_v = {i for i, v in enumerate(core["vias"]) if (round(v["x"], 4), round(v["y"], 4)) in gone_xy}
for kind, drop in (("traces", drop_t), ("vias", drop_v)):
    was = {key(t) for t in pub[kind]}
    kept = {key(t) for i, t in enumerate(core[kind]) if i not in drop}
    assert kept <= was, f"{kind}: core copper differs from the published board"
    gone = collections.Counter(json.loads(k)["net"] for k in was - kept)
    print(f"{kind}: {len(kept)} of {len(was)} identical to the published board; {sum(gone.values())} taken out or cut back:")
    print("   ", ", ".join(f"{n} {k}" if k > 1 else n for n, k in sorted(gone.items())))

PROTECTED = ("DDR_", "EMMC_", "HDMI_TX", "PCIE", "USB", "MIPI", "LPDDR")
touched = sorted({core["traces"][i]["net"] for i in drop_t if core["traces"][i]["net"].startswith(PROTECTED)}
                 | {core["vias"][i]["net"] for i in drop_v if core["vias"][i]["net"].startswith(PROTECTED)})
assert not touched, f"protected copper touched: {touched}"
ddr = [t for t in core["traces"] if t["net"].startswith(("DDR_", "EMMC_"))]
print(f"DDR and eMMC: {len(ddr)} traces, all unchanged; no high-speed pair (HDMI, PCIe, USB, MIPI) copper touched")
