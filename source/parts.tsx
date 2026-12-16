// Component factory: netlist role -> tscircuit element. Roles are listed in design/roles.json.
import { makeHdmiProtection } from "./hdmi-protection"
import * as IMPORTS from "../imports"
import roles from "./design/roles.json"

/** SYR837 WLCSP-20, 0.4 mm pitch, the same pads as the imported footprint (pin n in column (n-1)/4, row (n-1)%4)
 *  with an IPC courtyard: body 2.0 x 1.6 mm + 0.25 mm (the imported one is 5.2 x 4.9 mm). */
export function wlcsp20Footprint() {
  const pads: any[] = []
  for (let n = 1; n <= 20; n++) {
    const x = -0.8 + 0.4 * Math.floor((n - 1) / 4), y = -0.6 + 0.4 * ((n - 1) % 4)
    pads.push(<smtpad key={n} portHints={[`pin${n}`]} pcbX={`${x}mm`} pcbY={`${y}mm`} radius="0.104mm" shape="circle" />)
  }
  return <footprint>{pads}<courtyardoutline outline={[{ x: -1.25, y: -1.05 }, { x: 1.25, y: -1.05 }, { x: 1.25, y: 1.05 }, { x: -1.25, y: 1.05 }, { x: -1.25, y: -1.05 }]} /></footprint>
}

export function makePart(c: { ref: string; role: string; value: string }, place: any) {
  const r: any = (roles as any)[c.role]
  if (!r) throw new Error(`No role ${c.role} for ${c.ref}`)
  if (!place) throw new Error(`No placement for ${c.ref}`)
  const common: any = { name: c.ref, schX: place.schX ?? 0, schY: place.schY ?? 0, pcbX: place.x, pcbY: place.y, pcbRotation: place.rot ?? 0, layer: place.layer ?? "top" }
  if (r.edge) common.allowOffBoard = true  // edge connector: its body may reach past the board edge
  if (r.lcsc) common.supplierPartNumbers = { jlcpcb: [r.lcsc] }
  if (r.eco) return makeHdmiProtection(c as any, common)
  if (r.kind === "TP") return <testpoint key={c.ref} {...common} footprintVariant="pad" padDiameter={1} doNotPlace />  // a bare pad: nothing to assemble
  if (r.kind === "LED") return <led key={c.ref} {...common} color="red" footprint={r.fp} manufacturerPartNumber={r.mpn} />
  if (r.import) {
    const C = (IMPORTS as any)[r.import]
    if (!C) throw new Error(`No import ${r.import}`)
    const extra: any = c.role === "XTAL_24M" ? { loadCapacitance: "12pF" } : c.role === "XTAL_32K" ? { loadCapacitance: "12.5pF" } : c.role === "XTAL_12M" ? { loadCapacitance: "20pF" } : c.role === "XTAL_25M" ? { loadCapacitance: "12pF" } : c.role === "BUCK_CPU" ? { footprint: wlcsp20Footprint() } : {}
    if (r.mpn) extra.manufacturerPartNumber = r.mpn  // the LCSC part differs from the imported footprint's part (same footprint)
    return <C key={c.ref} {...common} {...extra} />
  }
  if (r.kind === "C") return <capacitor key={c.ref} {...common} capacitance={c.value} footprint={r.fp} />
  return <resistor key={c.ref} {...common} resistance={c.value} footprint={r.fp} />
}
