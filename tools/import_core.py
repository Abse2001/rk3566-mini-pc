"""Imports the frozen core from the published RK3566 module circuit (v0.1.44, the board that was ordered).

Writes core/core.json: every trace, via and plane of the module exactly as published, with net names, in the module's
own coordinates (board centre = 0,0). The CM4 connectors J1/J2 and the four mounting holes are not part of the core.
Usage: python3 tools/import_core.py work/published-0.1.44.circuit.json"""
import json
import sys

src = json.load(open(sys.argv[1]))
nets = {e["source_net_id"]: e["name"] for e in src if e["type"] == "source_net"}
trace_net = {}
for e in src:
    if e["type"] == "source_trace":
        names = {nets[n] for n in e.get("connected_source_net_ids", [])}
        assert len(names) == 1, e
        trace_net[e["source_trace_id"]] = next(iter(names))
placed = [e for e in src if e["type"] == "source_manually_placed_via"]
loose = [e for e in src if e["type"] == "pcb_via" and e["pcb_via_id"].startswith("pcb_via_") and "eco" not in e["pcb_via_id"] and not e.get("pcb_component_id") and e.get("pcb_group_id") is None]

traces, vias, pours = [], [], []
for e in src:
    if e["type"] == "pcb_trace":
        traces.append(dict(net=trace_net[e["source_trace_id"]], route=[dict(x=p["x"], y=p["y"], width=p["width"], layer=p["layer"]) for p in e["route"]]))
        assert all(p["route_type"] == "wire" for p in e["route"])
    elif e["type"] == "pcb_copper_pour":
        b = e["brep_shape"]
        pours.append(dict(net=nets[e["source_net_id"]], layer=e["layer"], outer=[[p["x"], p["y"]] for p in b["outer_ring"]["vertices"]],
                          holes=[[[p["x"], p["y"]] for p in r["vertices"]] for r in b["inner_rings"]]))
footprint_vias = []
unknown = []
for e in src:
    if e["type"] != "pcb_via":
        continue
    v = dict(x=e["x"], y=e["y"], d=e["outer_diameter"], hole=e["hole_diameter"])
    if e.get("source_trace_id"):
        v["net"] = trace_net[e["source_trace_id"]]
        (footprint_vias if e.get("pcb_group_id") else vias).append(v)
    else:
        unknown.append(v)
# manually placed vias carry their net in the matching source element (same order); the published source data has
# the same vias with net names, so use coordinates to be exact
by_xy = {}
import glob, re
for f in sorted(glob.glob("board-data/vias-*.ts")):
    text = open(f).read()
    for v in json.loads(json.loads(re.search(r'JSON\.parse\((".*")\)', text, re.S).group(1))):
        by_xy[(round(v["x"], 5), round(v["y"], 5))] = v["net"]
for v in unknown:
    v["net"] = by_xy[(round(v["x"], 5), round(v["y"], 5))]
    vias.append(v)
# copper left out on purpose (design/core-removals.json)
json.dump(dict(traces=traces, vias=vias, footprintVias=footprint_vias, pours=pours), open("work/core-pristine.json", "w"), separators=(",", ":"))
groups = [g for g in json.load(open("design/core-removals.json")).values() if isinstance(g, dict)]
gone_v = [xy for g in groups for xy in g["vias"]]
gone_t = {i for g in groups for i in g.get("traces", [])}
hit = lambda v: any(abs(v["x"] - x) < 0.03 and abs(v["y"] - y) < 0.03 for x, y in gone_v)
assert sum(map(hit, vias)) == len(gone_v), (sum(map(hit, vias)), len(gone_v))
vias = [v for v in vias if not hit(v)]
traces = [t for i, t in enumerate(traces) if i not in gone_t]
print(f"left out: {len(gone_t)} traces, {len(gone_v)} vias")
# which net each pad of the core's parts is on (the connectors J1/J2 are gone)
comp = {e["source_component_id"]: e["name"] for e in src if e["type"] == "source_component"}
port = {e["source_port_id"]: e for e in src if e["type"] == "source_port"}
ports = []
for e in src:
    if e["type"] == "source_trace":
        for pid in e.get("connected_source_port_ids", []):
            ref = comp[port[pid]["source_component_id"]]
            if ref not in ("J1", "J2"):
                ports.append(dict(sel=f".{ref} > .{port[pid]['name']}", net=trace_net[e["source_trace_id"]]))
json.dump(dict(traces=traces, vias=vias, footprintVias=footprint_vias, pours=pours, ports=ports), open("core/core.json", "w"), separators=(",", ":"))
print(f"core: {len(traces)} traces, {len(vias)} vias (+{len(footprint_vias)} in footprints), {len(pours)} planes")
