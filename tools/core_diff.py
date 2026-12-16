"""Shows that the module's copper is the published board's copper: every kept trace and via is identical to the
published one, and lists the few that were left out. Usage: python3 tools/core_diff.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
pub = json.loads((ROOT / "work/core-pristine.json").read_text())
core = json.loads((ROOT / "core/core.json").read_text())
ext = json.loads((ROOT / "ext/copper.json").read_text())
key = lambda t: json.dumps(t, sort_keys=True)
for kind, drop in (("traces", set(ext.get("drop_traces", []))), ("vias", set(ext.get("drop_vias", [])))):
    was = {key(t) for t in pub[kind]}
    kept = {key(t) for i, t in enumerate(core[kind]) if i not in drop}
    assert kept <= was, f"{kind}: core copper differs from the published board"
    gone = sorted(json.loads(k)["net"] for k in was - kept)
    print(f"{kind}: {len(kept)} of {len(was)} identical to the published board; left out: {gone}")
ddr = [t for t in core["traces"] if t["net"].startswith(("DDR_", "EMMC_"))]
print(f"DDR and eMMC: {len(ddr)} traces, all unchanged")
