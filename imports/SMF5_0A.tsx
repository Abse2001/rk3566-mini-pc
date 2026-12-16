import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["C"],
  pin2: ["A"]
} as const

const pinAttributes = {
  pin2: {isPassive: true},
  pin1: {isPassive: true}
} satisfies NonNullable<ChipProps["pinAttributes"]>

export const SMF5_0A = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      pinAttributes={pinAttributes}
      symbol={
        <symbol>
          <port name="pin2" pinNumber={2} aliases={["A"]} direction="right" schX={0.4} schY={0} schStemLength={0.3} />
          <port name="pin1" pinNumber={1} aliases={["C"]} direction="left" schX={-0.4} schY={0} schStemLength={0.3} />
          <schematicpath points={[{"x":-0.18,"y":0.18},{"x":-0.1,"y":0.1},{"x":-0.1,"y":-0.1},{"x":-0.02,"y":-0.18}]} strokeColor="#880000" />
          <schematicpath svgPath="M 0.1 -0.12 L -0.1 0 L 0.1 0.14 Z" strokeColor="#880000" />
          <schematictext schX={0} schY={0.38} text="{NAME}" fontSize={0.2} anchor="bottom_center" />
        </symbol>
      }
      supplierPartNumbers={{
  "jlcpcb": [
    "C193402"
  ]
}}
      manufacturerPartNumber="SMF5.0A"
      footprint={<footprint>
        <smtpad portHints={["pin2"]} pcbX="1.634998mm" pcbY="0mm" width="1.1999976mm" height="1.1999976mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-1.634998mm" pcbY="0mm" width="1.1999976mm" height="1.1999976mm" shape="rect" />
<silkscreenpath route={[{"x":-0.7167625999999245,"y":0.8762238000001616},{"x":-0.7167625999999245,"y":-0.876223800000048}]} />
<silkscreenpath route={[{"x":-1.3762228000000505,"y":-0.9262363999999934},{"x":1.3762227999999368,"y":-0.9262363999999934}]} />
<silkscreenpath route={[{"x":-1.3762228000000505,"y":0.9262364000001071},{"x":1.3762227999999368,"y":0.9262364000001071}]} />
<silkscreenpath route={[{"x":1.3762227999999368,"y":0.9262364000001071},{"x":1.3762227999999368,"y":0.7331963999999971}]} />
<silkscreenpath route={[{"x":1.3762227999999368,"y":-0.9262363999999934},{"x":1.3762227999999368,"y":-0.7331963999999971}]} />
<silkscreentext text="{NAME}" pcbX="0mm" pcbY="1.9906mm" anchorAlignment="center" fontSize="1mm" />
<fabricationnotepath route={[{"x":-2.032000000000039,"y":0.1270000000000664},{"x":-2.032000000000039,"y":-0.06502399999988029},{"x":-1.2640056000001323,"y":-0.06502399999988029},{"x":-1.2640056000001323,"y":0.1270000000000664},{"x":-2.032000000000039,"y":0.1270000000000664}]} strokeWidth="0mm" isFilled hasStroke={false} />
<fabricationnotepath route={[{"x":2.0349972000000207,"y":0.09603740000000016},{"x":2.0349972000000207,"y":-0.09598659999994652},{"x":1.2670027999998865,"y":-0.09598659999994652},{"x":1.2670027999998865,"y":0.09603740000000016},{"x":2.0349972000000207,"y":0.09603740000000016}]} strokeWidth="0mm" isFilled hasStroke={false} />
<fabricationnotepath route={[{"x":1.7470374000000675,"y":-0.3839972000000671},{"x":1.5550133999998934,"y":-0.3839972000000671},{"x":1.5550133999998934,"y":0.3839972000000671},{"x":1.7470374000000675,"y":0.3839972000000671},{"x":1.7470374000000675,"y":-0.3839972000000671}]} strokeWidth="0mm" isFilled hasStroke={false} />
<courtyardoutline outline={[{"x":-2.4849967999998626,"y":1.1499982000000273},{"x":2.4849967999998626,"y":1.1499982000000273},{"x":2.4849967999998626,"y":-1.1499981999999136},{"x":-2.4849967999998626,"y":-1.1499981999999136},{"x":-2.4849967999998626,"y":1.1499982000000273}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C193402.obj?uuid=d3ea67013c27406dbdf25a993737fb84",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C193402.step?uuid=d3ea67013c27406dbdf25a993737fb84",
        pcbRotationOffset: 180,
        modelOriginPosition: { x: 0, y: 0, z: 0.09 },
      }}
      {...props}
    />
  )
}