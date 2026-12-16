import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["VCC1"],
  pin2: ["D_NEG1"],
  pin3: ["D_POS1"],
  pin4: ["GND1"],
  pin5: ["VCC2"],
  pin6: ["D_NEG2"],
  pin7: ["D_POS2"],
  pin8: ["GND2"],
  pin9: ["SHELL1"],
  pin10: ["SHELL2"],
  pin11: ["SHELL3"],
  pin12: ["SHELL4"]
} as const

const pinAttributes = {
  pin1: {requiresPower: true},
  pin4: {requiresGround: true},
  pin5: {requiresPower: true},
  pin8: {requiresGround: true}
} as const

export const AF_SS_JB17_6 = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C456021"
  ]
}}
      manufacturerPartNumber="AF SS-JB17.6"
      footprint={<footprint>
        <platedhole  portHints={["pin1"]} pcbX="-3.499993mm" pcbY="2.449957mm" holeDiameter="0.999998mm" rectPadWidth="1.5999968mm" rectPadHeight="1.5999968mm" shape="circular_hole_with_rect_pad" />
<platedhole  portHints={["pin2"]} pcbX="-0.999871mm" pcbY="2.449957mm" outerDiameter="1.5999968mm" holeDiameter="0.999998mm" shape="circle" />
<platedhole  portHints={["pin3"]} pcbX="1.000125mm" pcbY="2.449957mm" outerDiameter="1.5999968mm" holeDiameter="0.999998mm" shape="circle" />
<platedhole  portHints={["pin4"]} pcbX="3.499993mm" pcbY="2.449957mm" outerDiameter="1.5999968mm" holeDiameter="0.999998mm" shape="circle" />
<platedhole  portHints={["pin5"]} pcbX="-3.499993mm" pcbY="-0.149987mm" holeDiameter="0.999998mm" rectPadWidth="1.5999968mm" rectPadHeight="1.5999968mm" shape="circular_hole_with_rect_pad" />
<platedhole  portHints={["pin6"]} pcbX="-0.999871mm" pcbY="-0.149987mm" outerDiameter="1.5999968mm" holeDiameter="0.999998mm" shape="circle" />
<platedhole  portHints={["pin7"]} pcbX="1.000125mm" pcbY="-0.149987mm" outerDiameter="1.5999968mm" holeDiameter="0.999998mm" shape="circle" />
<platedhole  portHints={["pin8"]} pcbX="3.499993mm" pcbY="-0.149987mm" outerDiameter="1.5999968mm" holeDiameter="0.999998mm" shape="circle" />
<platedhole  portHints={["pin9"]} pcbX="-6.550025mm" pcbY="2.850007mm" outerDiameter="2.999994mm" holeDiameter="2.3000208mm" shape="circle" />
<platedhole  portHints={["pin10"]} pcbX="6.550025mm" pcbY="2.850007mm" outerDiameter="2.999994mm" holeDiameter="2.3000208mm" shape="circle" />
<platedhole  portHints={["pin11"]} pcbX="-6.550025mm" pcbY="-2.850007mm" outerDiameter="2.999994mm" holeDiameter="2.3000208mm" shape="circle" />
<platedhole  portHints={["pin12"]} pcbX="6.550025mm" pcbY="-2.850007mm" outerDiameter="2.999994mm" holeDiameter="2.3000208mm" shape="circle" />
<silkscreenpath route={[{"x":7.3659999999999854,"y":-4.376445399999966},{"x":7.3659999999999854,"y":-12.826999999999884},{"x":-7.3659999999999854,"y":-12.826999999999884}]} />
<silkscreenpath route={[{"x":7.3659999999999854,"y":1.3235686000000442},{"x":7.3659999999999854,"y":-1.3235686000000442}]} />
<silkscreenpath route={[{"x":-7.3659999999999854,"y":4.376445399999966},{"x":-7.3659999999999854,"y":4.826000000000022},{"x":7.3659999999999854,"y":4.826000000000022},{"x":7.3659999999999854,"y":4.376445399999966}]} />
<silkscreenpath route={[{"x":-7.3659999999999854,"y":-1.3235686000000442},{"x":-7.3659999999999854,"y":1.3235686000000442}]} />
<silkscreenpath route={[{"x":-7.3659999999999854,"y":-12.826999999999884},{"x":-7.3659999999999854,"y":-4.376445399999966}]} />
<silkscreentext text="{NAME}" pcbX="0.005207mm" pcbY="5.831207mm" anchorAlignment="center" fontSize="1mm" />
<fabricationnotepath route={[{"x":-5.080000000000041,"y":-12.826999999999884},{"x":-5.080000000000041,"y":-5.20699999999988},{"x":5.079999999999927,"y":-5.20699999999988},{"x":5.079999999999927,"y":-12.826999999999884},{"x":4.699000000000069,"y":-12.826999999999884},{"x":4.699000000000069,"y":-5.587999999999965},{"x":-4.698999999999955,"y":-5.587999999999965},{"x":-4.698999999999955,"y":-12.826999999999884},{"x":-5.080000000000041,"y":-12.826999999999884}]} strokeWidth="0mm" isFilled hasStroke={false} />
<courtyardoutline outline={[{"x":-8.300022000000013,"y":4.600004000000013},{"x":8.300021999999899,"y":4.600004000000013},{"x":8.300021999999899,"y":-11.091964599999983},{"x":-8.300022000000013,"y":-11.091964599999983},{"x":-8.300022000000013,"y":4.600004000000013}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C456021.obj?uuid=49889e8479314b9894f916135c24ddd0",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C456021.step?uuid=49889e8479314b9894f916135c24ddd0",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: -0.000025400000026820635, y: 3.8619685999998765, z: -4.0908489999999995 },
      }}
      {...props}
    />
  )
}