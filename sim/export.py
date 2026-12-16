"""Writes the board as the simulator reads it: work/sim/copper.json (core copper as kept + mini PC copper) and
work/sim/pads.json (every pad with its net). Usage: python3 sim/export.py"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from geom import _net_names  # noqa: E402

core = json.loads((ROOT / "core/core.json").read_text())
ext = json.loads((ROOT / "ext/copper.json").read_text())
drop_t = set(ext.get("drop_traces", []))
drop_v = {(round(x, 4), round(y, 4)) for x, y in ext.get("drop_vias", [])}
traces, vias = [], []
for src, skip in ((core["traces"], drop_t), (ext["traces"], ())):
    for i, t in enumerate(src):
        if i in skip:
            continue
        run = []
        for p in t["route"]:      # one piece per layer and width
            if run and (p["layer"], p["width"]) != (run[-1]["layer"], run[-1]["width"]):
                traces.append(run)
                run = []
            run.append(dict(p, net=t["net"]))
        traces.append(run)
traces = [dict(net=r[0]["net"], layer=r[0]["layer"], w=r[0]["width"], pts=[dict(x=p["x"], y=p["y"]) for p in r]) for r in traces if len(r) > 1]
for src, skip in ((core["vias"], drop_v), (core.get("footprintVias", []), ()), (ext["vias"], ())):
    vias += [dict(x=v["x"], y=v["y"], net=v.get("net"), d=v["d"], hole=v["hole"]) for v in src if (round(v["x"], 4), round(v["y"], 4)) not in skip and v.get("net")]

data = json.loads((ROOT / "work/parts.circuit.json").read_text())
port_net, _ = _net_names(data)
ref = {c["pcb_component_id"]: s["name"] for c in data if c["type"] == "pcb_component"
       for s in data if s["type"] == "source_component" and s["source_component_id"] == c["source_component_id"]}
port = {e["pcb_port_id"]: e for e in data if e["type"] == "pcb_port"}
pads = []
for e in data:
    if e["type"] not in ("pcb_smtpad", "pcb_plated_hole"):
        continue
    net = port_net.get(port.get(e.get("pcb_port_id"), {}).get("source_port_id"))
    w = e.get("width", e.get("outer_width", e.get("rect_pad_width", 2 * e.get("radius", e.get("outer_diameter", 0) / 2))))
    h = e.get("height", e.get("outer_height", e.get("rect_pad_height", w)))
    if round(e.get("ccw_rotation", 0)) % 180 == 90:
        w, h = h, w
    names = [n.replace("pin", "") for n in e.get("port_hints", []) if not n.startswith("unnamed")] or ["?"]
    for layer in ([e["layer"]] if "layer" in e else ["top", "bottom"]):
        pads.append(dict(ref=ref.get(e["pcb_component_id"]), names=names, net=net, x=e["x"], y=e["y"], w=w, h=h,
                         shape="circle" if e["shape"] == "circle" else "rect", layer=layer, rot=0))
out = ROOT / "work/sim"
out.mkdir(parents=True, exist_ok=True)
(out / "copper.json").write_text(json.dumps(dict(traces=traces, vias=vias)))
(out / "pads.json").write_text(json.dumps(dict(pads=pads)))
print(f"work/sim: {len(traces)} traces, {len(vias)} vias, {len(pads)} pads")
