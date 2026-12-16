// RK3566 mini PC: the RK3566 + LPDDR4X module's core (unchanged copper, same parts) on a larger board with
// HDMI, two USB-A ports, gigabit Ethernet, a USB-C power/device port, microSD and a 40-pin header.
// Parts and placement come from source/design; all copper comes from board-data/ (written by tools/gen_data.py
// from the frozen core and the added routes). Nothing is autorouted: the copper is placed as saved.
import { makePart } from "./source/parts"
import netlist from "./source/design/netlist.json"
import placement from "./source/design/placement.json"
import board from "./source/design/board.json"
import data from "./board-data"
import silk from "./board-data/silkscreen.json"

const B = board.outline
const [FX, FY] = board.frame
const place = placement as any
// build.mts can ask for the parts alone (placement work): the copper is then left out
const partsOnly = (globalThis as any).__MINIPC_PARTS_ONLY === true

export default () => (
  <board
    outline={[{ x: B.x0, y: B.y0 }, { x: B.x1, y: B.y0 }, { x: B.x1, y: B.y1 }, { x: B.x0, y: B.y1 }]}
    layers={6}
    thickness={1.2}
    routingDisabled
    schematicDisabled
    schAutoLayoutEnabled={false}
    minTraceWidth={0.09}
    minTraceToPadEdgeClearance={0.1}
    minViaHoleDiameter={0.15}
    minViaPadDiameter={0.25}
    isViaInPadAllowed={true}
    title="RK3566 mini PC"
  >
    <group pcbX={-FX} pcbY={-FY}>
      {(netlist.components as any[]).map((c) => makePart(c, place[c.ref]))}
    </group>
    {(board.holes as any[]).map((h, i) => (
      <hole key={`H${i + 1}`} name={`H${i + 1}`} pcbX={h.x} pcbY={h.y} diameter={h.d} />
    ))}
    {/* netlist: every pad to its net */}
    {(data.ports as any[]).map((p, i) => (
      <trace key={`n${i}`} from={p.sel} to={`net.${p.net}`} />
    ))}
    {/* saved copper (board coordinates) */}
    {!partsOnly && (data.traces as any[]).map((t, i) => (
      <pcbtrace key={`t${i}`} route={t.route} source_trace_id={t.st} />
    ))}
    {!partsOnly && (data.vias as any[]).map((v, i) => (
      <via key={`v${i}`} pcbX={v.x} pcbY={v.y} fromLayer="top" toLayer="bottom" holeDiameter={v.hole} outerDiameter={v.d} connectsTo={`net.${v.net}`} />
    ))}
    {!partsOnly && (data.pours as any[]).map((p, i) => (
      <copperpour key={`p${i}`} connectsTo={`net.${p.net}`} layer={p.layer} outline={p.outline} clearance={0} coveredWithSolderMask={true} />
    ))}
    {(silk.paths as any[]).map((p, i) => (
      <silkscreenpath key={`sp${i}`} layer={p.layer} strokeWidth={p.w} route={p.route.map(([x, y]: number[]) => ({ x, y }))} />
    ))}
    {(silk.texts as any[]).map((t, i) => (
      <silkscreentext key={`st${i}`} layer={t.layer} pcbX={t.x} pcbY={t.y} fontSize={t.size} text={t.text} anchorAlignment="center" />
    ))}
    {(silk.circles as any[]).map((c, i) => (
      <silkscreencircle key={`sc${i}`} layer={c.layer} pcbX={c.x} pcbY={c.y} radius={c.r} strokeWidth={c.w} />
    ))}
  </board>
)
