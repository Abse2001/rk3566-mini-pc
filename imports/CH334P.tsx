import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["XO"],
  pin2: ["XI"],
  pin3: ["DM4"],
  pin4: ["DP4"],
  pin5: ["DM3"],
  pin6: ["DP3"],
  pin7: ["DM2"],
  pin8: ["DP2"],
  pin9: ["DM1"],
  pin10: ["DP1"],
  pin11: ["DMU"],
  pin12: ["DPU"],
  pin13: ["N_RESET","CDP"],
  pin14: ["PGANG"],
  pin15: ["V5"],
  pin16: ["VDD33"],
  pin17: ["GND"]
} as const

const pinAttributes = {
  pin17: {requiresGround: true}
} as const

export const CH334P = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      supplierPartNumbers={{
  "jlcpcb": [
    "C5373042"
  ]
}}
      manufacturerPartNumber="CH334P"
      footprint={<footprint>
        <smtpad portHints={["pin1"]} pcbX="-0.750062mm" pcbY="-1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="-0.249936mm" pcbY="-1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="0.249936mm" pcbY="-1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="0.750062mm" pcbY="-1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="1.450086mm" pcbY="-0.750062mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="1.450086mm" pcbY="-0.249936mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="1.450086mm" pcbY="0.249936mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="1.450086mm" pcbY="0.750062mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="0.750062mm" pcbY="1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="0.249936mm" pcbY="1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="-0.249936mm" pcbY="1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="-0.750062mm" pcbY="1.450086mm" width="0.2800096mm" height="0.6649974mm" shape="rect" />
<smtpad portHints={["pin13"]} pcbX="-1.450086mm" pcbY="0.750062mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin14"]} pcbX="-1.450086mm" pcbY="0.249936mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin15"]} pcbX="-1.450086mm" pcbY="-0.249936mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin16"]} pcbX="-1.450086mm" pcbY="-0.750062mm" width="0.6649974mm" height="0.2800096mm" shape="rect" />
<smtpad portHints={["pin17"]} pcbX="0mm" pcbY="0mm" width="1.6999966mm" height="1.6999966mm" shape="rect" />
<silkscreenpath route={[{"x":-1.0804906000000756,"y":-1.5761969999999792},{"x":-1.5761970000000929,"y":-1.0804906000000756}]} />
<silkscreenpath route={[{"x":-1.5761970000000929,"y":1.0804906000000756},{"x":-1.5761970000000929,"y":1.5761970000000929},{"x":-1.0804906000000756,"y":1.5761970000000929}]} />
<silkscreenpath route={[{"x":1.5761969999998655,"y":1.0804906000000756},{"x":1.5761969999998655,"y":1.5761970000000929},{"x":1.0804905999999619,"y":1.5761970000000929}]} />
<silkscreenpath route={[{"x":-1.5761970000000929,"y":-1.0804906000000756},{"x":-1.5761970000000929,"y":-1.5761969999999792},{"x":-1.0804906000000756,"y":-1.5761969999999792}]} />
<silkscreenpath route={[{"x":1.5761969999998655,"y":-1.0804906000000756},{"x":1.5761969999998655,"y":-1.5761969999999792},{"x":1.0804905999999619,"y":-1.5761969999999792}]} />
<silkscreencircle pcbX="-1.143mm" pcbY="-1.905mm" radius="0.07493mm" />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="2.778mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-2.0325846999999158,"y":2.0325846999999158},{"x":2.032584699999802,"y":2.0325846999999158},{"x":2.032584699999802,"y":-2.032584699999802},{"x":-2.0325846999999158,"y":-2.032584699999802},{"x":-2.0325846999999158,"y":2.0325846999999158}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C5373042.obj?uuid=6e50ae26fe4f4c2a8ee6b5b5bc616dea",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C5373042.step?uuid=6e50ae26fe4f4c2a8ee6b5b5bc616dea",
        pcbRotationOffset: 90,
        modelOriginPosition: { x: 0, y: -0.000012699999956566899, z: 0 },
      }}
      {...props}
    />
  )
}