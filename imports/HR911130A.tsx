import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin11: ["pin11"],
  pin12: ["pin12"],
  pin13: ["pin13"],
  pin14: ["pin14"],
  pin15: ["P1"],
  pin16: ["MDI0_POS","P2"],
  pin17: ["MDI0_NEG","P3"],
  pin18: ["MDI1_POS","P4"],
  pin19: ["MDI2_POS","P5"],
  pin20: ["MDI2_NEG","P6"],
  pin21: ["MDI1_NEG","P7"],
  pin22: ["MDI3_POS","P8"],
  pin23: ["SHIELD1"],
  pin24: ["SHIELD0"],
  pin25: ["MDI3_NEG","P9"],
  pin26: ["P10"]
} as const

export const HR911130A = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      symbol={
        <symbol>
          <schematicpath points={[{"x":2.08,"y":1.04},{"x":1.68,"y":1.04},{"x":1.68,"y":1.7},{"x":0.74,"y":1.7},{"x":0.74,"y":1.52}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.64 1.52 A 0.051 0.051 0 0 0 0.58 1.48" strokeColor="#880000" />
          <schematicpath svgPath="M 0.58 1.48 A 0.04 0.04 0 0 0 0.54 1.52" strokeColor="#880000" />
          <schematicpath svgPath="M 0.54 1.52 A 0.051 0.051 0 0 0 0.48 1.48" strokeColor="#880000" />
          <schematicpath svgPath="M 0.48 1.48 A 0.04 0.04 0 0 0 0.44 1.52" strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":1.52},{"x":0.44,"y":1.7}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":1.7},{"x":-0.22,"y":1.7}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 1.7 A 0.051 0.051 0 0 1 -0.26 1.64" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 1.64 A 0.04 0.04 0 0 1 -0.22 1.6" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 1.6 A 0.0721 0.0721 0 0 1 -0.26 1.54" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 1.54 A 0.04 0.04 0 0 1 -0.22 1.5" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 1.5 A 0.051 0.051 0 0 1 -0.26 1.44" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 1.44 A 0.04 0.04 0 0 1 -0.22 1.4" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 1.4 A 0.051 0.051 0 0 1 -0.26 1.34" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 1.34 A 0.04 0.04 0 0 1 -0.22 1.3" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 1.3 A 0.051 0.051 0 0 1 -0.26 1.24" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 1.24 A 0.04 0.04 0 0 1 -0.22 1.2" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 1.2 A 0.051 0.051 0 0 1 -0.26 1.14" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 1.14 A 0.04 0.04 0 0 1 -0.22 1.1" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.22,"y":1.1},{"x":0.14,"y":1.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.14,"y":1.1},{"x":0.44,"y":1.1},{"x":0.44,"y":1.32}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.42,"y":1.44},{"x":0.74,"y":1.44}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.42,"y":1.4},{"x":0.74,"y":1.4}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.32,"y":1.7},{"x":-0.32,"y":1.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.4,"y":1.7},{"x":-0.4,"y":1.1}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 1.1 A 0.051 0.051 0 0 1 -0.46 1.14" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 1.14 A 0.06 0.06 0 0 1 -0.52 1.2" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 1.2 A 0.0721 0.0721 0 0 1 -0.46 1.24" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 1.24 A 0.06 0.06 0 0 1 -0.52 1.3" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 1.3 A 0.051 0.051 0 0 1 -0.46 1.34" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 1.34 A 0.06 0.06 0 0 1 -0.52 1.4" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 1.4 A 0.051 0.051 0 0 1 -0.46 1.44" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 1.44 A 0.06 0.06 0 0 1 -0.52 1.5" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 1.5 A 0.051 0.051 0 0 1 -0.46 1.54" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 1.54 A 0.06 0.06 0 0 1 -0.52 1.6" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 1.6 A 0.051 0.051 0 0 1 -0.46 1.64" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 1.64 A 0.06 0.06 0 0 1 -0.52 1.7" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":1.7},{"x":-2.2,"y":1.7}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":1.4},{"x":-1.12,"y":1.4}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.22,"y":1.4},{"x":0.3,"y":1.4},{"x":0.3,"y":1.2},{"x":0.9,"y":1.2}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.26,"y":-2.4},{"x":-1.26,"y":-2.6}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.1,"y":2.46},{"x":-0.1,"y":2.26}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.1,"y":2.26},{"x":-0.1,"y":2.06}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.1,"y":2.06},{"x":0.1,"y":2.26}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1,"y":2.26},{"x":-0.02,"y":2.38}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.02,"y":2.38},{"x":-0.06,"y":2.42}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.06,"y":2.42},{"x":-0.1,"y":2.46}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1,"y":2.46},{"x":0.1,"y":2.26}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1,"y":2.26},{"x":0.1,"y":2.06}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.1,"y":2.26},{"x":-0.4,"y":2.26}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1,"y":2.26},{"x":0.4,"y":2.26}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.06,"y":2.42},{"x":0.08,"y":2.58}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.02,"y":2.38},{"x":0.14,"y":2.52}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.08,"y":2.58},{"x":0.02,"y":2.56}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.08,"y":2.58},{"x":0.06,"y":2.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.14,"y":2.52},{"x":0.06,"y":2.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.14,"y":2.52},{"x":0.12,"y":2.46}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.2432,"y":2.4594},{"x":-1.2432,"y":2.2594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.2432,"y":2.2594},{"x":-1.2432,"y":2.0594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.2432,"y":2.0594},{"x":-1.4432,"y":2.2594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.4432,"y":2.2594},{"x":-1.3232,"y":2.3794}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.3232,"y":2.3794},{"x":-1.2832,"y":2.4194}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.2832,"y":2.4194},{"x":-1.2432,"y":2.4594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.4432,"y":2.4594},{"x":-1.4432,"y":2.2594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.4432,"y":2.2594},{"x":-1.4432,"y":2.0594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.2432,"y":2.2594},{"x":-1.0032,"y":2.2594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.44,"y":2.26},{"x":-1.8,"y":2.26}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.2832,"y":2.4194},{"x":-1.4232,"y":2.5794}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.3232,"y":2.3794},{"x":-1.4832,"y":2.5194}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.4232,"y":2.5794},{"x":-1.3632,"y":2.5594}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.4232,"y":2.5794},{"x":-1.4032,"y":2.4994}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.4832,"y":2.5194},{"x":-1.4032,"y":2.4994}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.4832,"y":2.5194},{"x":-1.4632,"y":2.4594}]} strokeColor="#880000" />
          <schematiccircle center={{ x: -1.9, y: -0.5 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -1.9, y: 0.3 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -1.9, y: 1.1 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -1.9, y: -1.4 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -2.2, y: 1.7 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -2.2, y: 0.9 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -2.2, y: 0.1 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -2.2, y: -0.8 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -2.14, y: -2.8 }} radius={0.04} strokeWidth={0.02} color="#8D2323" />
          <schematiccircle center={{ x: -2.14, y: -3 }} radius={0.04} strokeWidth={0.02} color="#8D2323" />
          <schematictext schX={2.18} schY={1} text="J8" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={2.18} schY={0.8} text="J7" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={2.18} schY={0.6} text="J6 RX-" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={2.18} schY={0.4} text="J5" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={2.18} schY={0.2} text="J4" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={2.18} schY={0} text="J3 RX+" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={2.18} schY={-0.2} text="J2 TX-" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={2.18} schY={-0.4} text="J1 TX+" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={-0.257813} schY={1.9} text="Yellow LED" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={-1.619725} schY={1.88} text="Green LED" fontSize={0.1} anchor="left" color="#000000" schRotation={0} />
          <schematictext schX={-1.4674} schY={-2.2004} text="1000pF" fontSize={0.1} anchor="left" color="#8D2323" schRotation={0} />
          <schematictext schX={-1.3674} schY={-2.3404} text="2KV" fontSize={0.1} anchor="left" color="#8D2323" schRotation={0} />
          <schematicrect schX={2.48} schY={1.05} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <schematicrect schX={2.48} schY={0.85} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <schematicrect schX={2.48} schY={0.65} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <schematicrect schX={2.48} schY={0.45} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <schematicrect schX={2.48} schY={0.25} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <schematicrect schX={2.48} schY={0.05} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <schematicrect schX={2.48} schY={-0.15} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <schematicrect schX={2.48} schY={-0.35} width={0.8} height={0.1} strokeWidth={0.02} color="#880000" isFilled fillColor="#880000" />
          <port name="pin16" pinNumber={16} aliases={["MDI0_POS","P2"]} direction="left" schX={-2.6} schY={-1.4} schStemLength={0.6} />
          <port name="pin17" pinNumber={17} aliases={["MDI0_NEG","P3"]} direction="left" schX={-2.6} schY={-0.9} schStemLength={0.4} />
          <port name="pin21" pinNumber={21} aliases={["MDI1_NEG","P7"]} direction="left" schX={-2.6} schY={0.1} schStemLength={0.4} />
          <port name="pin20" pinNumber={20} aliases={["MDI2_NEG","P6"]} direction="left" schX={-2.6} schY={0.9} schStemLength={0.4} />
          <port name="pin25" pinNumber={25} aliases={["MDI3_NEG","P9"]} direction="left" schX={-2.6} schY={1.7} schStemLength={0.4} />
          <port name="pin18" pinNumber={18} aliases={["MDI1_POS","P4"]} direction="left" schX={-2.6} schY={-0.5} schStemLength={0.6} />
          <port name="pin19" pinNumber={19} aliases={["MDI2_POS","P5"]} direction="left" schX={-2.6} schY={0.3} schStemLength={0.6} />
          <port name="pin22" pinNumber={22} aliases={["MDI3_POS","P8"]} direction="left" schX={-2.6} schY={1.1} schStemLength={0.6} />
          <port name="pin24" pinNumber={24} aliases={["SHIELD0"]} direction="left" schX={-2.6} schY={-2.9} schStemLength={0.4} />
          <port name="pin23" pinNumber={23} aliases={["SHIELD1"]} direction="left" schX={-2.6} schY={-3.1} schStemLength={0.4} />
          <port name="pin14" pinNumber={14} aliases={["14"]} direction="up" schX={-0.4} schY={3.1} schStemLength={0.6} />
          <port name="pin13" pinNumber={13} aliases={["13"]} direction="up" schX={0.4} schY={3.1} schStemLength={0.6} />
          <port name="pin11" pinNumber={11} aliases={["11"]} direction="up" schX={-1} schY={3.1} schStemLength={0.6} />
          <port name="pin12" pinNumber={12} aliases={["12"]} direction="up" schX={-1.8} schY={3.1} schStemLength={0.6} />
          <schematicpath svgPath="M 0.74 1.52 A 0.051 0.051 0 0 0 0.68 1.48" strokeColor="#880000" />
          <schematicpath svgPath="M 0.68 1.48 A 0.04 0.04 0 0 0 0.64 1.52" strokeColor="#880000" />
          <schematicpath svgPath="M 0.64 1.32 A 0.051 0.051 0 0 1 0.58 1.36" strokeColor="#880000" />
          <schematicpath svgPath="M 0.58 1.36 A 0.04 0.04 0 0 1 0.54 1.32" strokeColor="#880000" />
          <schematicpath svgPath="M 0.54 1.32 A 0.051 0.051 0 0 1 0.48 1.36" strokeColor="#880000" />
          <schematicpath svgPath="M 0.48 1.36 A 0.04 0.04 0 0 1 0.44 1.32" strokeColor="#880000" />
          <schematicpath svgPath="M 0.74 1.32 A 0.051 0.051 0 0 1 0.68 1.36" strokeColor="#880000" />
          <schematicpath svgPath="M 0.68 1.36 A 0.04 0.04 0 0 1 0.64 1.32" strokeColor="#880000" />
          <schematicpath points={[{"x":0.74,"y":1.32},{"x":0.74,"y":1.1},{"x":1.3,"y":1.1},{"x":1.3,"y":0.84},{"x":2.08,"y":0.84}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":1.1},{"x":-2,"y":1.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.74,"y":0.9},{"x":0.74,"y":0.72}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.64 0.72 A 0.051 0.051 0 0 0 0.58 0.68" strokeColor="#880000" />
          <schematicpath svgPath="M 0.58 0.68 A 0.04 0.04 0 0 0 0.54 0.72" strokeColor="#880000" />
          <schematicpath svgPath="M 0.54 0.72 A 0.051 0.051 0 0 0 0.48 0.68" strokeColor="#880000" />
          <schematicpath svgPath="M 0.48 0.68 A 0.04 0.04 0 0 0 0.44 0.72" strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":0.72},{"x":0.44,"y":0.9}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":0.9},{"x":-0.22,"y":0.9}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0.9 A 0.051 0.051 0 0 1 -0.26 0.84" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 0.84 A 0.04 0.04 0 0 1 -0.22 0.8" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0.8 A 0.0721 0.0721 0 0 1 -0.26 0.74" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 0.74 A 0.04 0.04 0 0 1 -0.22 0.7" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0.7 A 0.051 0.051 0 0 1 -0.26 0.64" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 0.64 A 0.04 0.04 0 0 1 -0.22 0.6" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0.6 A 0.051 0.051 0 0 1 -0.26 0.54" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 0.54 A 0.04 0.04 0 0 1 -0.22 0.5" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0.5 A 0.051 0.051 0 0 1 -0.26 0.44" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 0.44 A 0.04 0.04 0 0 1 -0.22 0.4" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0.4 A 0.051 0.051 0 0 1 -0.26 0.34" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 0.34 A 0.04 0.04 0 0 1 -0.22 0.3" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.22,"y":0.3},{"x":0.14,"y":0.3}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.14,"y":0.3},{"x":0.44,"y":0.3},{"x":0.44,"y":0.52}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.42,"y":0.64},{"x":0.74,"y":0.64}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.42,"y":0.6},{"x":0.74,"y":0.6}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.32,"y":0.9},{"x":-0.32,"y":0.3}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.4,"y":0.9},{"x":-0.4,"y":0.3}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 0.3 A 0.051 0.051 0 0 1 -0.46 0.34" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 0.34 A 0.06 0.06 0 0 1 -0.52 0.4" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 0.4 A 0.0721 0.0721 0 0 1 -0.46 0.44" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 0.44 A 0.06 0.06 0 0 1 -0.52 0.5" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 0.5 A 0.051 0.051 0 0 1 -0.46 0.54" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 0.54 A 0.06 0.06 0 0 1 -0.52 0.6" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 0.6 A 0.051 0.051 0 0 1 -0.46 0.64" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 0.64 A 0.06 0.06 0 0 1 -0.52 0.7" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 0.7 A 0.051 0.051 0 0 1 -0.46 0.74" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 0.74 A 0.06 0.06 0 0 1 -0.52 0.8" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 0.8 A 0.051 0.051 0 0 1 -0.46 0.84" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 0.84 A 0.06 0.06 0 0 1 -0.52 0.9" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":0.9},{"x":-2.2,"y":0.9}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":0.6},{"x":-1.12,"y":0.6}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.22,"y":0.6},{"x":0.3,"y":0.6}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.74 0.72 A 0.051 0.051 0 0 0 0.68 0.68" strokeColor="#880000" />
          <schematicpath svgPath="M 0.68 0.68 A 0.04 0.04 0 0 0 0.64 0.72" strokeColor="#880000" />
          <schematicpath svgPath="M 0.64 0.52 A 0.051 0.051 0 0 1 0.58 0.56" strokeColor="#880000" />
          <schematicpath svgPath="M 0.58 0.56 A 0.04 0.04 0 0 1 0.54 0.52" strokeColor="#880000" />
          <schematicpath svgPath="M 0.54 0.52 A 0.051 0.051 0 0 1 0.48 0.56" strokeColor="#880000" />
          <schematicpath svgPath="M 0.48 0.56 A 0.04 0.04 0 0 1 0.44 0.52" strokeColor="#880000" />
          <schematicpath svgPath="M 0.74 0.52 A 0.051 0.051 0 0 1 0.68 0.56" strokeColor="#880000" />
          <schematicpath svgPath="M 0.68 0.56 A 0.04 0.04 0 0 1 0.64 0.52" strokeColor="#880000" />
          <schematicpath points={[{"x":0.74,"y":0.52},{"x":0.74,"y":0.26},{"x":2.08,"y":0.26}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":0.3},{"x":-2,"y":0.3}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.74,"y":0.1},{"x":0.74,"y":-0.08}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.64 -0.08 A 0.051 0.051 0 0 0 0.58 -0.12" strokeColor="#880000" />
          <schematicpath svgPath="M 0.58 -0.12 A 0.04 0.04 0 0 0 0.54 -0.08" strokeColor="#880000" />
          <schematicpath svgPath="M 0.54 -0.08 A 0.051 0.051 0 0 0 0.48 -0.12" strokeColor="#880000" />
          <schematicpath svgPath="M 0.48 -0.12 A 0.04 0.04 0 0 0 0.44 -0.08" strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":-0.08},{"x":0.44,"y":0.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":0.1},{"x":-0.22,"y":0.1}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0.1 A 0.051 0.051 0 0 1 -0.26 0.04" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 0.04 A 0.04 0.04 0 0 1 -0.22 0" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 0 A 0.0721 0.0721 0 0 1 -0.26 -0.06" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -0.06 A 0.04 0.04 0 0 1 -0.22 -0.1" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -0.1 A 0.051 0.051 0 0 1 -0.26 -0.16" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -0.16 A 0.04 0.04 0 0 1 -0.22 -0.2" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -0.2 A 0.051 0.051 0 0 1 -0.26 -0.26" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -0.26 A 0.04 0.04 0 0 1 -0.22 -0.3" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -0.3 A 0.051 0.051 0 0 1 -0.26 -0.36" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -0.36 A 0.04 0.04 0 0 1 -0.22 -0.4" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -0.4 A 0.051 0.051 0 0 1 -0.26 -0.46" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -0.46 A 0.04 0.04 0 0 1 -0.22 -0.5" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.22,"y":-0.5},{"x":0.14,"y":-0.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.14,"y":-0.5},{"x":0.44,"y":-0.5},{"x":0.44,"y":-0.28}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.42,"y":-0.16},{"x":0.74,"y":-0.16}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.42,"y":-0.2},{"x":0.74,"y":-0.2}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.32,"y":0.1},{"x":-0.32,"y":-0.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.4,"y":0.1},{"x":-0.4,"y":-0.5}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -0.5 A 0.051 0.051 0 0 1 -0.46 -0.46" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -0.46 A 0.06 0.06 0 0 1 -0.52 -0.4" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -0.4 A 0.0721 0.0721 0 0 1 -0.46 -0.36" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -0.36 A 0.06 0.06 0 0 1 -0.52 -0.3" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -0.3 A 0.051 0.051 0 0 1 -0.46 -0.26" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -0.26 A 0.06 0.06 0 0 1 -0.52 -0.2" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -0.2 A 0.051 0.051 0 0 1 -0.46 -0.16" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -0.16 A 0.06 0.06 0 0 1 -0.52 -0.1" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -0.1 A 0.051 0.051 0 0 1 -0.46 -0.06" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -0.06 A 0.06 0.06 0 0 1 -0.52 0" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 0 A 0.051 0.051 0 0 1 -0.46 0.04" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 0.04 A 0.06 0.06 0 0 1 -0.52 0.1" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":0.1},{"x":-2.2,"y":0.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":-0.2},{"x":-1.12,"y":-0.2}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.22,"y":-0.2},{"x":0.1,"y":-0.2}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.74 -0.08 A 0.051 0.051 0 0 0 0.68 -0.12" strokeColor="#880000" />
          <schematicpath svgPath="M 0.68 -0.12 A 0.04 0.04 0 0 0 0.64 -0.08" strokeColor="#880000" />
          <schematicpath svgPath="M 0.64 -0.28 A 0.051 0.051 0 0 1 0.58 -0.24" strokeColor="#880000" />
          <schematicpath svgPath="M 0.58 -0.24 A 0.04 0.04 0 0 1 0.54 -0.28" strokeColor="#880000" />
          <schematicpath svgPath="M 0.54 -0.28 A 0.051 0.051 0 0 1 0.48 -0.24" strokeColor="#880000" />
          <schematicpath svgPath="M 0.48 -0.24 A 0.04 0.04 0 0 1 0.44 -0.28" strokeColor="#880000" />
          <schematicpath svgPath="M 0.74 -0.28 A 0.051 0.051 0 0 1 0.68 -0.24" strokeColor="#880000" />
          <schematicpath svgPath="M 0.68 -0.24 A 0.04 0.04 0 0 1 0.64 -0.28" strokeColor="#880000" />
          <schematicpath points={[{"x":0.74,"y":-0.28},{"x":0.74,"y":-0.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":-0.5},{"x":-2,"y":-0.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":2.08,"y":-0.14},{"x":1.58,"y":-0.14},{"x":1.58,"y":-0.8},{"x":0.76,"y":-0.8}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.76,"y":-0.8},{"x":0.76,"y":-0.98}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.66 -0.98 A 0.051 0.051 0 0 0 0.6 -1.02" strokeColor="#880000" />
          <schematicpath svgPath="M 0.6 -1.02 A 0.04 0.04 0 0 0 0.56 -0.98" strokeColor="#880000" />
          <schematicpath svgPath="M 0.56 -0.98 A 0.051 0.051 0 0 0 0.5 -1.02" strokeColor="#880000" />
          <schematicpath svgPath="M 0.5 -1.02 A 0.04 0.04 0 0 0 0.46 -0.98" strokeColor="#880000" />
          <schematicpath points={[{"x":0.46,"y":-0.98},{"x":0.46,"y":-0.8}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.46,"y":-0.8},{"x":-0.22,"y":-0.8}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -0.8 A 0.051 0.051 0 0 1 -0.26 -0.86" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -0.86 A 0.04 0.04 0 0 1 -0.22 -0.9" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -0.9 A 0.0721 0.0721 0 0 1 -0.26 -0.96" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -0.96 A 0.04 0.04 0 0 1 -0.22 -1" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -1 A 0.051 0.051 0 0 1 -0.26 -1.06" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -1.06 A 0.04 0.04 0 0 1 -0.22 -1.1" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -1.1 A 0.051 0.051 0 0 1 -0.26 -1.16" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -1.16 A 0.04 0.04 0 0 1 -0.22 -1.2" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -1.2 A 0.051 0.051 0 0 1 -0.26 -1.26" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -1.26 A 0.04 0.04 0 0 1 -0.22 -1.3" strokeColor="#880000" />
          <schematicpath svgPath="M -0.22 -1.3 A 0.051 0.051 0 0 1 -0.26 -1.36" strokeColor="#880000" />
          <schematicpath svgPath="M -0.26 -1.36 A 0.04 0.04 0 0 1 -0.22 -1.4" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.22,"y":-1.4},{"x":0.46,"y":-1.4},{"x":0.46,"y":-1.18}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":-1.06},{"x":0.76,"y":-1.06}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.44,"y":-1.1},{"x":0.76,"y":-1.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.32,"y":-0.8},{"x":-0.32,"y":-1.4}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.4,"y":-0.8},{"x":-0.4,"y":-1.4}]} strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -1.4 A 0.051 0.051 0 0 1 -0.46 -1.36" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -1.36 A 0.06 0.06 0 0 1 -0.52 -1.3" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -1.3 A 0.0721 0.0721 0 0 1 -0.46 -1.26" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -1.26 A 0.06 0.06 0 0 1 -0.52 -1.2" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -1.2 A 0.051 0.051 0 0 1 -0.46 -1.16" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -1.16 A 0.06 0.06 0 0 1 -0.52 -1.1" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -1.1 A 0.051 0.051 0 0 1 -0.46 -1.06" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -1.06 A 0.06 0.06 0 0 1 -0.52 -1" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -1 A 0.051 0.051 0 0 1 -0.46 -0.96" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -0.96 A 0.06 0.06 0 0 1 -0.52 -0.9" strokeColor="#880000" />
          <schematicpath svgPath="M -0.52 -0.9 A 0.051 0.051 0 0 1 -0.46 -0.86" strokeColor="#880000" />
          <schematicpath svgPath="M -0.46 -0.86 A 0.06 0.06 0 0 1 -0.52 -0.8" strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":-0.8},{"x":-2.2,"y":-0.8}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":-1.1},{"x":-1.12,"y":-1.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.24,"y":-1.1},{"x":-0.12,"y":-1.1}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.76 -0.98 A 0.051 0.051 0 0 0 0.7 -1.02" strokeColor="#880000" />
          <schematicpath svgPath="M 0.7 -1.02 A 0.04 0.04 0 0 0 0.66 -0.98" strokeColor="#880000" />
          <schematicpath svgPath="M 0.66 -1.18 A 0.051 0.051 0 0 1 0.6 -1.14" strokeColor="#880000" />
          <schematicpath svgPath="M 0.6 -1.14 A 0.04 0.04 0 0 1 0.56 -1.18" strokeColor="#880000" />
          <schematicpath svgPath="M 0.56 -1.18 A 0.051 0.051 0 0 1 0.5 -1.14" strokeColor="#880000" />
          <schematicpath svgPath="M 0.5 -1.14 A 0.04 0.04 0 0 1 0.46 -1.18" strokeColor="#880000" />
          <schematicpath svgPath="M 0.76 -1.18 A 0.051 0.051 0 0 1 0.7 -1.14" strokeColor="#880000" />
          <schematicpath svgPath="M 0.7 -1.14 A 0.04 0.04 0 0 1 0.66 -1.18" strokeColor="#880000" />
          <schematicpath points={[{"x":0.76,"y":-1.18},{"x":0.76,"y":-1.4}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.52,"y":-1.4},{"x":-2,"y":-1.4}]} strokeColor="#880000" />
          <schematicpath points={[{"x":2.08,"y":-0.34},{"x":1.7,"y":-0.34},{"x":1.7,"y":-1.4},{"x":0.76,"y":-1.4}]} strokeColor="#880000" />
          <schematicpath points={[{"x":2.08,"y":0.04},{"x":1.48,"y":0.04},{"x":1.48,"y":-0.5},{"x":0.74,"y":-0.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":2.08,"y":0.64},{"x":1.3,"y":0.64},{"x":1.3,"y":0.1},{"x":0.74,"y":0.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.74,"y":0.9},{"x":1.1,"y":0.9},{"x":1.1,"y":0.44},{"x":2.08,"y":0.44}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-1.12,"y":1.4},{"x":-1.12,"y":-1.9},{"x":-2,"y":-1.9}]} strokeColor="#880000" />
          <port name="pin15" pinNumber={15} aliases={["P1"]} direction="left" schX={-2.6} schY={-1.9} schStemLength={0.6} />
          <port name="pin26" pinNumber={26} aliases={["P10"]} direction="left" schX={-2.6} schY={-2.5} schStemLength={0.6} />
          <schematiccircle center={{ x: -2, y: -1.9 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematiccircle center={{ x: -2.02, y: -2.5 }} radius={0.1} strokeWidth={0.02} color="#880000" />
          <schematicpath points={[{"x":-1.2,"y":-2.4},{"x":-1.2,"y":-2.6}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.12,"y":-1.94},{"x":-0.18,"y":-2}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.18,"y":-2},{"x":-0.08,"y":-2.04}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.08,"y":-2.04},{"x":-0.18,"y":-2.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.18,"y":-2.1},{"x":-0.08,"y":-2.14}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.08,"y":-2.14},{"x":-0.18,"y":-2.2}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.18,"y":-2.2},{"x":-0.08,"y":-2.24}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.08,"y":-2.24},{"x":-0.18,"y":-2.3}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.18,"y":-2.3},{"x":-0.12,"y":-2.34}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.12,"y":-2.34},{"x":-0.12,"y":-2.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.12,"y":-1.1},{"x":-0.12,"y":-1.94}]} strokeColor="#880000" />
          <schematicpath points={[{"x":-0.12,"y":-2.5},{"x":-1.2,"y":-2.5}]} strokeColor="#880000" />
          <schematictext schX={-0.1994} schY={-2.32788} text="75ohm" fontSize={0.1} anchor="left" color="#8D2323" schRotation={-270} />
          <schematicpath points={[{"x":0.299,"y":-1.9318},{"x":0.239,"y":-1.9918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.239,"y":-1.9918},{"x":0.339,"y":-2.0318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.339,"y":-2.0318},{"x":0.239,"y":-2.0918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.239,"y":-2.0918},{"x":0.339,"y":-2.1318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.339,"y":-2.1318},{"x":0.239,"y":-2.1918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.239,"y":-2.1918},{"x":0.339,"y":-2.2318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.339,"y":-2.2318},{"x":0.239,"y":-2.2918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.239,"y":-2.2918},{"x":0.299,"y":-2.3318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.299,"y":-2.3318},{"x":0.299,"y":-2.4918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.3,"y":0.6},{"x":0.3,"y":-1.92}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.3,"y":-2.5},{"x":0.1,"y":-2.5}]} strokeColor="#880000" />
          <schematictext schX={0.22086} schY={-2.32788} text="75ohm" fontSize={0.1} anchor="left" color="#8D2323" schRotation={-270} />
          <schematicpath points={[{"x":0.9,"y":-1.94},{"x":0.84,"y":-2}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.84,"y":-2},{"x":0.94,"y":-2.04}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.94,"y":-2.04},{"x":0.84,"y":-2.1}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.84,"y":-2.1},{"x":0.94,"y":-2.14}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.94,"y":-2.14},{"x":0.84,"y":-2.2}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.84,"y":-2.2},{"x":0.94,"y":-2.24}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.94,"y":-2.24},{"x":0.84,"y":-2.3}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.84,"y":-2.3},{"x":0.9,"y":-2.34}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.9,"y":-2.34},{"x":0.9,"y":-2.5}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.9,"y":1.2},{"x":0.9,"y":-1.94}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.9,"y":-2.5},{"x":0.3,"y":-2.5}]} strokeColor="#880000" />
          <schematictext schX={0.820937} schY={-2.328125} text="75ohm" fontSize={0.1} anchor="left" color="#8D2323" schRotation={-270} />
          <schematicpath points={[{"x":0.0994,"y":-1.9318},{"x":0.0394,"y":-1.9918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.0394,"y":-1.9918},{"x":0.1394,"y":-2.0318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1394,"y":-2.0318},{"x":0.0394,"y":-2.0918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.0394,"y":-2.0918},{"x":0.1394,"y":-2.1318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1394,"y":-2.1318},{"x":0.0394,"y":-2.1918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.0394,"y":-2.1918},{"x":0.1394,"y":-2.2318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1394,"y":-2.2318},{"x":0.0394,"y":-2.2918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.0394,"y":-2.2918},{"x":0.0994,"y":-2.3318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.0994,"y":-2.3318},{"x":0.0994,"y":-2.4918}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1,"y":-0.2},{"x":0.0994,"y":-1.9318}]} strokeColor="#880000" />
          <schematicpath points={[{"x":0.1,"y":-2.5},{"x":-0.12,"y":-2.5}]} strokeColor="#880000" />
          <schematictext schX={0.02054} schY={-2.3281} text="75ohm" fontSize={0.1} anchor="left" color="#8D2323" schRotation={-270} />
          <schematicpath points={[{"x":-1.26,"y":-2.5},{"x":-2,"y":-2.5}]} strokeColor="#880000" />
          <schematicrect schX={0.4} schY={-0.3} width={5.4} height={5.8} strokeWidth={0.02} color="#880000" />
          <schematictext schX={-0.035} schY={3.32} text="{NAME}" fontSize={0.2} anchor="bottom_center" />
        </symbol>
      }
      supplierPartNumbers={{
  "jlcpcb": [
    "C54408"
  ]
}}
      manufacturerPartNumber="HR911130A"
      footprint={<footprint>
        <hole pcbX="-5.715mm" pcbY="1.95104385mm" diameter="3.2499808mm" />
<hole pcbX="5.715mm" pcbY="1.95104385mm" diameter="3.2499808mm" />
<platedhole  portHints={["pin15"]} pcbX="5.72008mm" pcbY="-6.93895615mm" holeDiameter="0.9099804mm" rectPadWidth="1.524mm" rectPadHeight="1.524mm" shape="circular_hole_with_rect_pad" />
<platedhole  portHints={["pin16"]} pcbX="4.54914mm" pcbY="-4.39895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin17"]} pcbX="3.18008mm" pcbY="-6.93895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin18"]} pcbX="2.00914mm" pcbY="-4.39895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin19"]} pcbX="0.64008mm" pcbY="-6.93895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin20"]} pcbX="-0.53086mm" pcbY="-4.39895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin21"]} pcbX="-1.89992mm" pcbY="-6.93895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin22"]} pcbX="-3.07086mm" pcbY="-4.39895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin23"]} pcbX="7.744968mm" pcbY="-1.09949615mm" outerDiameter="2.159mm" holeDiameter="1.700022mm" shape="circle" />
<platedhole  portHints={["pin24"]} pcbX="-7.744968mm" pcbY="-1.09949615mm" outerDiameter="2.159mm" holeDiameter="1.700022mm" shape="circle" />
<platedhole  portHints={["pin14"]} pcbX="-6.625082mm" pcbY="6.85095785mm" outerDiameter="1.6999966mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin13"]} pcbX="-4.085082mm" pcbY="6.85095785mm" outerDiameter="1.6999966mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin11"]} pcbX="6.625082mm" pcbY="6.85095785mm" outerDiameter="1.6999966mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin12"]} pcbX="4.085082mm" pcbY="6.85095785mm" outerDiameter="1.6999966mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin25"]} pcbX="-4.43992mm" pcbY="-6.93895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<platedhole  portHints={["pin26"]} pcbX="-5.61086mm" pcbY="-4.39895615mm" outerDiameter="1.524mm" holeDiameter="0.9099804mm" shape="circle" />
<silkscreenpath route={[{"x":-8.019973800000002,"y":0.18190845000000877},{"x":-8.019973800000002,"y":12.832962650000013}]} />
<silkscreenpath route={[{"x":8.019973800000002,"y":-2.380900749999981},{"x":8.019973800000002,"y":-8.448986149999996},{"x":-8.019973800000002,"y":-8.448986149999996},{"x":-8.019973800000002,"y":-2.380900749999981}]} />
<silkscreenpath route={[{"x":-8.019973800000002,"y":12.85097125},{"x":8.019973800000002,"y":12.85097125},{"x":8.019973800000002,"y":0.18190845000000877}]} />
<silkscreenpath route={[{"x":-7.100061999999994,"y":12.751123850000013},{"x":-7.100061999999994,"y":11.150923850000012},{"x":-4.999989999999997,"y":11.150923850000012},{"x":-4.999989999999997,"y":11.951023850000013}]} />
<silkscreenpath route={[{"x":-4.999989999999997,"y":11.951023850000013},{"x":-4.999989999999997,"y":12.751123850000013}]} />
<silkscreenpath route={[{"x":4.999228000000016,"y":12.651047849999998},{"x":4.999228000000016,"y":11.050847850000025},{"x":7.0992999999999995,"y":11.050847850000025},{"x":7.0992999999999995,"y":11.850947850000011}]} />
<silkscreenpath route={[{"x":7.0992999999999995,"y":11.850947850000011},{"x":7.0992999999999995,"y":12.651047849999998}]} />
<silkscreentext text="{NAME}" pcbX="0.0127mm" pcbY="13.87304385mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-9.074467999999996,"y":13.114966650000014},{"x":9.074467999999996,"y":13.114966650000014},{"x":9.074467999999996,"y":-8.684990749999997},{"x":-9.074467999999996,"y":-8.684990749999997},{"x":-9.074467999999996,"y":13.114966650000014}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C54408.obj?uuid=f15bb7af6fbd45879953a8d982067ae0",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C54408.step?uuid=f15bb7af6fbd45879953a8d982067ae0",
        pcbRotationOffset: 180,
        modelOriginPosition: { x: 0, y: 2.215487950000008, z: -0.000008000000000230045 },
      }}
      {...props}
    />
  )
}