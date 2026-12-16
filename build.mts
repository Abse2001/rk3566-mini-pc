// Renders index.tsx to index.circuit.json. Nothing is autorouted: the copper is placed as saved.
// `tsx build.mts --parts` renders the parts alone to work/parts.circuit.json (fast, for placement work).
import { Circuit } from "@tscircuit/core"
import { createElement } from "react"
import { writeFileSync } from "node:fs"

const partsOnly = process.argv.includes("--parts")
;(globalThis as any).__MINIPC_PARTS_ONLY = partsOnly
const Board = (await import("./index.tsx")).default
const data = (await import("./board-data")).default
const circuit = new Circuit()
circuit.add(createElement(Board as any))
await circuit.renderUntilSettled()
const json = circuit.getCircuitJson()
const count = (t: string) => json.filter((e: any) => e.type === t).length
if (!partsOnly && count("pcb_trace") !== (data.traces as any[]).length) throw new Error(`Copper dropped during rendering: ${count("pcb_trace")} of ${(data.traces as any[]).length} traces`)
if (json.some((e: any) => e.type === "source_failed_to_create_component_error")) throw new Error("Component creation failed")
writeFileSync(new URL(partsOnly ? "./work/parts.circuit.json" : "./index.circuit.json", import.meta.url), JSON.stringify(json))
const errors = json.filter((e: any) => e.type.includes("error"))
const kinds: Record<string, number> = {}
for (const e of errors) kinds[(e as any).type] = (kinds[(e as any).type] ?? 0) + 1
console.log(`Built ${json.length} circuit elements; diagnostics: ${JSON.stringify(kinds)}`)
for (const e of errors.filter((e: any) => !e.type.includes("courtyard")).slice(0, 12)) console.log(" ", (e as any).type, ((e as any).message ?? "").slice(0, 160))
