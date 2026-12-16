import type { ChipProps } from "@tscircuit/props"

const pinLabels = {
  pin1: ["TMDSData2_POS"],
  pin2: ["TMDSData2Shield"],
  pin3: ["TMDSData2_NEG"],
  pin4: ["TMDSData1_POS"],
  pin5: ["TMDSData1Shield"],
  pin6: ["TMDSData1_NEG"],
  pin7: ["TMDSData0_POS"],
  pin8: ["TMDSData0Shield"],
  pin9: ["TMDSData0_NEG"],
  pin10: ["TMDSClock_POS"],
  pin11: ["TMDSClockShield"],
  pin12: ["TMDSClock_NEG"],
  pin13: ["CEC"],
  pin14: ["Reserved_N_C_"],
  pin15: ["SCL"],
  pin16: ["SDA"],
  pin17: ["DDC","CECGround"],
  pin18: ["5VPower_POS"],
  pin19: ["HotPlugDetect"],
  pin20: ["EH"]
} as const

export const HDMI_19PIN_043 = (props: ChipProps<typeof pinLabels>) => {
  return (
    <chip
      pinLabels={pinLabels}
      supplierPartNumbers={{
  "jlcpcb": [
    "C2858275"
  ]
}}
      manufacturerPartNumber="HDMI 19PIN 043"
      footprint={<footprint>
        <platedhole  portHints={["pin20"]} pcbX="-7.250049mm" pcbY="1.9750088mm" holeWidth="0.700024mm" holeHeight="2.2999954mm" outerWidth="1.499997mm" outerHeight="3.2999934mm" shape="pill" />
<platedhole  portHints={["pin21"]} pcbX="-7.250049mm" pcbY="-3.9849742mm" holeWidth="0.700024mm" holeHeight="1.499997mm" outerWidth="1.499997mm" outerHeight="2.2999954mm" shape="pill" />
<platedhole  portHints={["pin22"]} pcbX="7.250049mm" pcbY="-3.9849742mm" holeWidth="0.700024mm" holeHeight="1.499997mm" outerWidth="1.499997mm" outerHeight="2.2999954mm" shape="pill" />
<platedhole  portHints={["pin23"]} pcbX="7.250049mm" pcbY="1.9750088mm" holeWidth="0.700024mm" holeHeight="2.2999954mm" outerWidth="1.499997mm" outerHeight="3.2999934mm" shape="pill" />
<smtpad portHints={["pin19"]} pcbX="-4.499991mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin18"]} pcbX="-4.000119mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin17"]} pcbX="-3.499993mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin16"]} pcbX="-3.000121mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin15"]} pcbX="-2.499995mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin14"]} pcbX="-2.000123mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin13"]} pcbX="-1.499997mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin12"]} pcbX="-1.000125mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin11"]} pcbX="-0.499999mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin10"]} pcbX="-0.000127mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin9"]} pcbX="0.499999mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin8"]} pcbX="0.999871mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin7"]} pcbX="1.499997mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin6"]} pcbX="1.999869mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin5"]} pcbX="2.499995mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin4"]} pcbX="2.999867mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin3"]} pcbX="3.499993mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin2"]} pcbX="3.999865mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<smtpad portHints={["pin1"]} pcbX="4.499991mm" pcbY="2.7349768mm" width="0.2999994mm" height="2.5999948mm" shape="rect" />
<silkscreenpath route={[{"x":-4.881219599999895,"y":3.354965399999969},{"x":-6.394704000000047,"y":3.354965399999969}]} />
<silkscreenpath route={[{"x":6.39460239999994,"y":3.354965399999969},{"x":4.881092599999988,"y":3.354965399999969}]} />
<silkscreenpath route={[{"x":7.499959600000011,"y":-2.676340800000048},{"x":7.499959600000011,"y":0.12632059999987177}]} />
<silkscreenpath route={[{"x":7.499959600000011,"y":-8.524995600000125},{"x":7.499959600000011,"y":-5.373668400000156}]} />
<silkscreenpath route={[{"x":-7.500061199999891,"y":-2.676340800000048},{"x":-7.500061199999891,"y":0.12632059999987177}]} />
<silkscreenpath route={[{"x":-7.500061199999891,"y":-8.145037000000116},{"x":-7.500061199999891,"y":-5.373668400000156}]} />
<silkscreenpath route={[{"x":7.499959600000011,"y":-8.524995600000125},{"x":-7.500061199999891,"y":-8.524995600000125}]} />
<silkscreencircle pcbX="5.379847mm" pcbY="4.0250428mm" radius="0.249936mm" />
<silkscreentext text="{NAME}" pcbX="-0.003683mm" pcbY="5.2792968mm" anchorAlignment="center" fontSize="1mm" />
<courtyardoutline outline={[{"x":-8.250047499999937,"y":4.284974199999965},{"x":8.25004750000005,"y":4.284974199999965},{"x":8.25004750000005,"y":-8.739994400000114},{"x":-8.250047499999937,"y":-8.739994400000114},{"x":-8.250047499999937,"y":4.284974199999965}]} />
      </footprint>}
      cadModel={{
        objUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2858275.obj?uuid=f46fe3f4c8f44e598acbf3eff6bdf745",
        stepUrl: "https://modelcdn.tscircuit.com/easyeda_models/assets/C2858275.step?uuid=f46fe3f4c8f44e598acbf3eff6bdf745",
        pcbRotationOffset: 0,
        modelOriginPosition: { x: 0, y: 2.4650128000001814, z: -3.425004 },
      }}
      {...props}
    />
  )
}