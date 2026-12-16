import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["pin1"],
  pin2: ["pin2"],
  pin3: ["pin3"],
  pin4: ["pin4"],
  pin5: ["pin5"],
  pin6: ["pin6"],
  pin7: ["pin7"],
  pin8: ["pin8"],
  pin9: ["pin9"],
  pin10: ["pin10"],
  pin11: ["pin11"],
  pin12: ["pin12"],
  pin13: ["pin13"],
  pin14: ["pin14"],
  pin15: ["pin15"],
  pin16: ["pin16"],
  pin17: ["pin17"],
  pin18: ["pin18"],
  pin19: ["pin19"],
  pin20: ["pin20"],
  pin21: ["pin21"],
  pin22: ["pin22"],
  pin23: ["pin23"],
  pin24: ["pin24"],
  pin25: ["pin25"],
  pin26: ["pin26"],
  pin27: ["pin27"],
  pin28: ["pin28"],
  pin29: ["pin29"],
  pin30: ["pin30"],
  pin31: ["pin31"],
  pin32: ["pin32"],
  pin33: ["pin33"],
  pin34: ["pin34"],
  pin35: ["pin35"],
  pin36: ["pin36"],
  pin37: ["pin37"],
  pin38: ["pin38"],
  pin39: ["pin39"],
  pin40: ["pin40"]
} as const

export const A_2_54mm_2_20P___ = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      supplierPartNumbers={{
  "jlcpcb": [
    "C50980"
  ]
}}
      manufacturerPartNumber="2.54mm 2*20P直排针"
      footprint={<footprint>
        <platedhole  portHints={["pin1"]} pcbX="-24.13mm" pcbY="-1.27mm" holeDiameter="1.1000232mm" rectPadWidth="1.5748mm" rectPadHeight="1.7999964mm" shape="circular_hole_with_rect_pad" />
<platedhole  portHints={["pin2"]} pcbX="-24.13mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin3"]} pcbX="-21.59mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin4"]} pcbX="-21.59mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin5"]} pcbX="-19.05mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin6"]} pcbX="-19.05mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin7"]} pcbX="-16.51mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin8"]} pcbX="-16.51mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin9"]} pcbX="-13.97mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin10"]} pcbX="-13.97mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin11"]} pcbX="-11.43mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin12"]} pcbX="-11.43mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin13"]} pcbX="-8.89mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin14"]} pcbX="-8.89mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin15"]} pcbX="-6.35mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin16"]} pcbX="-6.35mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin17"]} pcbX="-3.81mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin18"]} pcbX="-3.81mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin19"]} pcbX="-1.27mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin20"]} pcbX="-1.27mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin21"]} pcbX="1.27mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin22"]} pcbX="1.27mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin23"]} pcbX="3.81mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin24"]} pcbX="3.81mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin25"]} pcbX="6.35mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin26"]} pcbX="6.35mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin27"]} pcbX="8.89mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin28"]} pcbX="8.89mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin29"]} pcbX="11.43mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin30"]} pcbX="11.43mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin31"]} pcbX="13.97mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin32"]} pcbX="13.97mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin33"]} pcbX="16.51mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin34"]} pcbX="16.51mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin35"]} pcbX="19.05mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin36"]} pcbX="19.05mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin37"]} pcbX="21.59mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin38"]} pcbX="21.59mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin39"]} pcbX="24.13mm" pcbY="-1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<platedhole  portHints={["pin40"]} pcbX="24.13mm" pcbY="1.27mm" outerDiameter="1.7999964mm" holeDiameter="1.1000232mm" shape="circle" />
<silkscreenpath route={[{"x":-25.400000000000034,"y":2.539999999999992},{"x":-25.400000000000034,"y":-2.5400000000000205},{"x":25.399999999999977,"y":-2.5400000000000205},{"x":25.399999999999977,"y":2.539999999999992},{"x":-25.400000000000034,"y":2.539999999999992}]} />
<silkscreentext text="{NAME}" pcbX="-0.0127mm" pcbY="3.54mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-25.64994919999998,"y":2.749994999999956},{"x":25.649949200000037,"y":2.749994999999956},{"x":25.649949200000037,"y":-2.7499950000000126},{"x":-25.64994919999998,"y":-2.7499950000000126},{"x":-25.64994919999998,"y":2.749994999999956}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C50980.obj?uuid=fc7321c6cfe543859ba794a20e96833b",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C50980.step?uuid=fc7321c6cfe543859ba794a20e96833b",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: 0, z: -0.000005999999999950489 },
      }}
      {...props}
    />
  )
}