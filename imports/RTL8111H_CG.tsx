import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["MDIP0"],
  pin2: ["MDIN0"],
  pin3: ["AVDD102"],
  pin4: ["MDIP1"],
  pin5: ["MDIN1"],
  pin6: ["MDIP2"],
  pin7: ["MDIN2"],
  pin8: ["AVDD103"],
  pin9: ["MDIP3"],
  pin10: ["MDIN3"],
  pin11: ["AVDD331"],
  pin12: ["CLKREQB"],
  pin13: ["HSIP"],
  pin14: ["HSIN"],
  pin15: ["REFCLK_P"],
  pin16: ["REFCLK_N"],
  pin17: ["HSOP"],
  pin18: ["HSON"],
  pin19: ["PERSTB"],
  pin20: ["ISOLATEB"],
  pin21: ["LANWAKEB"],
  pin22: ["DVDD10"],
  pin23: ["VDDREG"],
  pin24: ["REGOUT"],
  pin25: ["LED2"],
  pin26: ["LED1","GPO"],
  pin27: ["LED0"],
  pin28: ["CKXTAL1"],
  pin29: ["CKXTAL2"],
  pin30: ["AVDD101"],
  pin31: ["RSET"],
  pin32: ["AVDD332"],
  pin33: ["EP"]
} as const

export const RTL8111H_CG = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      supplierPartNumbers={{
  "jlcpcb": [
    "C2761340"
  ]
}}
      manufacturerPartNumber="RTL8111H-CG"
      footprint={<footprint>
        <smtpad portHints={["pin9"]} pcbX="-1.400048mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin10"]} pcbX="-0.999998mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin11"]} pcbX="-0.599948mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin12"]} pcbX="-0.199898mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin13"]} pcbX="0.199898mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin14"]} pcbX="0.599948mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin15"]} pcbX="0.999998mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin16"]} pcbX="1.400048mm" pcbY="-2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin25"]} pcbX="1.400048mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin26"]} pcbX="0.999998mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin27"]} pcbX="0.599948mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin28"]} pcbX="0.199898mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin29"]} pcbX="-0.199898mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin30"]} pcbX="-0.599948mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin31"]} pcbX="-0.999998mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin32"]} pcbX="-1.400048mm" pcbY="2.057019mm" width="0.1999996mm" height="0.6999986mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin33"]} pcbX="0mm" pcbY="-0.000381mm" width="2.7999944mm" height="2.7999944mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="-2.056892mm" pcbY="1.399921mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin2"]} pcbX="-2.056892mm" pcbY="1.000125mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin3"]} pcbX="-2.056892mm" pcbY="0.600075mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin4"]} pcbX="-2.056892mm" pcbY="0.200025mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin5"]} pcbX="-2.056892mm" pcbY="-0.200025mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin6"]} pcbX="-2.056892mm" pcbY="-0.600075mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin7"]} pcbX="-2.056892mm" pcbY="-0.999871mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin8"]} pcbX="-2.056892mm" pcbY="-1.399921mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin17"]} pcbX="2.056892mm" pcbY="-1.399921mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin18"]} pcbX="2.056892mm" pcbY="-0.999871mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin19"]} pcbX="2.056892mm" pcbY="-0.600075mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin20"]} pcbX="2.056892mm" pcbY="-0.200025mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin21"]} pcbX="2.056892mm" pcbY="0.200025mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin22"]} pcbX="2.056892mm" pcbY="0.600075mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin23"]} pcbX="2.056892mm" pcbY="1.000125mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<smtpad portHints={["pin24"]} pcbX="2.056892mm" pcbY="1.399921mm" width="0.6999986mm" height="0.1999996mm" radius="0.0999998mm" shape="pill" />
<silkscreenpath route={[{"x":1.7311370000000466,"y":1.999869000000018},{"x":1.9999452000000133,"y":1.999869000000018}]} />
<silkscreenpath route={[{"x":-2.0000467999999785,"y":1.7308830000000057},{"x":-2.0000467999999785,"y":1.999869000000018},{"x":-1.7312385999999833,"y":1.999869000000018}]} />
<silkscreenpath route={[{"x":-1.7312385999999833,"y":-2.000122999999988},{"x":-2.0000467999999785,"y":-2.000122999999988},{"x":-2.0000467999999785,"y":-1.7312385999999833}]} />
<silkscreenpath route={[{"x":1.9999452000000133,"y":-1.7312385999999833},{"x":1.9999452000000133,"y":-2.000122999999988},{"x":1.7311370000000466,"y":-2.000122999999988}]} />
<silkscreenpath route={[{"x":1.9999452000000133,"y":1.999869000000018},{"x":1.9999452000000133,"y":1.7308830000000057}]} />
<silkscreenpath route={[{"x":-2.309012399999972,"y":1.8090896000000072},{"x":-2.309012399999972,"y":1.8090896000000072}]} />
<silkscreentext text="{NAME}" pcbX="-0.054356mm" pcbY="3.410079mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-2.656891299999984,"y":2.6570183000000043},{"x":2.6568913000000123,"y":2.6570183000000043},{"x":2.6568913000000123,"y":-2.65701829999999},{"x":-2.656891299999984,"y":-2.65701829999999},{"x":-2.656891299999984,"y":2.6570183000000043}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2761340.obj?uuid=6dd4b697c6114e499488df6aa2ee6458",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2761340.step?uuid=6dd4b697c6114e499488df6aa2ee6458",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0.00005079999999679785, y: 0.00017779999998879248, z: 0 },
      }}
      {...props}
    />
  )
}