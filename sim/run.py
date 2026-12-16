"""Signal-integrity screen of the mini PC: every fast interface, three I/O corners each, against its spec mask.
Same engine and limits as the module's screen (sources in SOURCES.md); the links now end on the mini PC's own parts.
  python3 sim/export.py && python3 sim/run.py [workers]
Writes sim/results/minipc.json and prints one PASS/FAIL line per interface."""
import json, os, sys, time, math, concurrent.futures, traceback
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import engine, field2d

NAME = 'minipc'; WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 1
SIM = os.path.join(D, '..', 'work', 'sim')
CU = json.load(open(os.path.join(SIM, 'copper.json'))); PADS = json.load(open(os.path.join(SIM, 'pads.json')))['pads']

# ------------------------------------------------------------------ spec limits (sources in SOURCES.md)
DDR_SET = dict(ron=float(os.environ.get('DDR_RON', 40)), odt=float(os.environ.get('DDR_ODT', 60)), odt_ca=float(os.environ.get('DDR_ODT_CA', 60)))  # assumed register settings; +/-10 % after ZQ calibration
# RAM pin capacitance (typ, max, min) incl. package. K4U6E3S4AA is one 16 Gb die (both channels):
# die values per JEDEC/Micron LPDDR4X single die (CIO 0.7-1.3 pF, CI/CCK 0.5-0.9 pF) plus 0.3-1.0 pF package.
CIO_DQ = (1.6, 2.3, 1.0); CI_CA = (1.3, 1.9, 0.8)
DDR_RATE = int(os.environ.get('DDR_RATE', 3120))
# DDR_RATE: RK356x maximum is 1560 MHz (3120 MT/s, Rockchip rk3568_ddr_1560MHz loader); RAM part is rated 4266 MT/s
M_DQ = dict(h=0.140, w_ui=0.22, jitter_ui=0.10)     # JEDEC LPDDR4X DQ Rx mask, 3200 bin
M_CA = dict(h=0.175, w_ui=0.30, jitter_ui=0.10)     # JEDEC LPDDR4X CA Rx mask, 3200 bin
M_HDMI14 = dict(h=0.400, w_ui=0.70, jitter_ui=0.10, shape='diamond')  # HDMI TP1 source eye, Rbit <= 3.4 Gbps
def hdmi20_mask(r):
    g = r / 1000; return dict(h=(-19.66 * g * g + 106.74 * g + 209.58) / 1000, w_ui=-0.0332 * g * g + 0.2312 * g + 0.1998, jitter_ui=0.10, shape='diamond')
M_DPHY = dict(h=0.140, w_ui=0.30, jitter_ui=0.10)    # D-PHY HS-RX: +/-70 mV threshold, 0.15 UI setup + 0.15 UI hold
M_PCIE = dict(h=0.120, w_ui=0.40, jitter_ui=0.10, shape='diamond')    # PCIe 2.0 RX eye 120 mV / 0.40 UI
M_REFCLK = dict(h=0.300, w_ui=0.50, jitter_ui=0.0)   # HCSL +/-150 mV
M_USB = dict(h=0.600, w_ui=0.25, jitter_ui=0.0)      # USB 2.0 HS Template 1: +/-300 mV from 37.5 to 62.5 % UI (template includes jitter)
def cmos(vccq, vih_f, vil_f, w_ui): return dict(absolute=(vil_f * vccq, vih_f * vccq, 0.0), w_ui=w_ui, jitter_ui=0.10)

# ------------------------------------------------------------------ I/O corners
def ddr_io(direction, kind):
    out = []
    RON, ODT = DDR_SET['ron'], DDR_SET['odt_ca' if kind in ('CA', 'CK', 'CS') else 'odt']
    for c, (ron, odt, cin, cpad, tr, voh) in {'typ': (RON, ODT, None, None, 45, 0.33), 'weak_heavy': (RON * 1.1, ODT * 0.9, 'max', 'max', 70, 0.285),
                                              'strong_light': (RON * 0.9, ODT * 1.1, 'min', 'min', 25, 0.36)}.items():
        if kind in ('CA', 'CK', 'CS'):
            cin_r = {'CA': CI_CA, 'CK': CI_CA, 'CS': CI_CA}[kind]
        else: cin_r = CIO_DQ
        ctrl_c = (1.5, 2.0, 1.0)
        pick = lambda r: r[0] if c == 'typ' else (r[1] if c == 'weak_heavy' else r[2])
        if direction == 'write': cin_v, cpad_v = pick(cin_r), pick(ctrl_c)
        else: cin_v, cpad_v = pick(ctrl_c), pick(cin_r)
        out.append((c, dict(ron=ron, vamp=voh * (ron + odt) / odt, tr=tr, cpad_tx=cpad_v, lpkg=0.8, lpkg_rx=0.8, cin=cin_v, rterm=odt,
                            gamma_src=abs(ron - 45) / (ron + 45) + 0.05)))
    return out

def hdmi_io(rate, src_term_low=False):
    out = []
    for c, (swing, rs, tr, cp, cin, cesd, lesd, lc, cc) in {
        'typ': (0.5, 50, 45 if rate > 3400 else 75, 0.8, 0.5, 0.25, 1.0, 0.5, 0.3),
        'weak_heavy': (0.4, 75, 60 if rate > 3400 else 100, 1.2, 1.0, 0.32, 2.0, 1.0, 0.4),
        'strong_light': (0.6, 37.5, 42.5 if rate > 3400 else 75, 0.6, 0.5, 0.25, 1.0, 0.3, 0.2)}.items():
        if rate <= 3400 and not src_term_low: rsrc = 10000.0; I = swing / 50
        else:
            rs = float(os.environ.get('HDMI_RS', rs)) if rate <= 3400 else rs   # per-leg source termination override
            rsrc = rs; I = swing / (rs * 50 / (rs + 50))
        out.append((c, dict(current_mode=True, iamp=I, rsrc=rsrc, tr=tr, cpad_tx=cp, lpkg=1.0, lpkg_rx=0.2, cin=cin, rterm=50,
                            c_esd=cesd, l_esd=lesd, l_conn=lc, c_conn=cc, c_jack=0.3, l_jack=0.5, gamma_src=0.3)))
    return out

def diff_thev(vdpp, ron, rt, tr, cp, cin, lpkg=0.8, diff_term=None):
    vamp = (vdpp / 2) * (ron + rt) / rt
    d = dict(ron=ron, vamp=vamp / 2 * 2, tr=tr, cpad_tx=cp, lpkg=lpkg, cin=cin, gamma_src=abs(ron - 45) / (ron + 45) + 0.05)
    if diff_term: d['diff_term'] = diff_term
    else: d['rterm'] = rt
    return d

def cmos_io(ron_r, cin_r, tr_r, vccq=1.7):
    return [(c, dict(ron=ron_r[i], vamp=vccq, tr=tr_r[i], cpad_tx=1.5, lpkg=1.0, lpkg_rx=1.0, cin=cin_r[i], rterm=None, gamma_src=0.3))
            for i, c in enumerate(('typ', 'weak_heavy', 'strong_light'))]

# ------------------------------------------------------------------ job list
JOBS = []
def job(iface, label, legs, io, rate, mask, carrier=None, extra=None, taps=(1.0,)):
    for c, i in io: JOBS.append(dict(iface=iface, label=label, corner=c, legs=legs, io=i, rate=rate, mask=mask, carrier=carrier, extra=extra, taps=taps))

for ch in 'ab':
    for n in [f'DDR_DQ{i}_{ch}' for i in range(16)] + [f'DDR_DMI{i}_{ch}' for i in range(2)]:
        job('LPDDR4X DQ write', n, [(n, 'U1', 'U2')], ddr_io('write', 'DQ'), DDR_RATE, M_DQ)
        job('LPDDR4X DQ read', n, [(n, 'U2', 'U1')], ddr_io('read', 'DQ'), DDR_RATE, M_DQ)
    for i in range(2):
        p, q = f'DDR_DQS{i}_t_{ch}', f'DDR_DQS{i}_c_{ch}'
        job('LPDDR4X DQS write', p, [(p, 'U1', 'U2'), (q, 'U1', 'U2')], ddr_io('write', 'DQ'), DDR_RATE, M_DQ)
        job('LPDDR4X DQS read', p, [(p, 'U2', 'U1'), (q, 'U2', 'U1')], ddr_io('read', 'DQ'), DDR_RATE, M_DQ)
    for n in [f'DDR_CA{i}_{ch}' for i in range(6)]:
        job('LPDDR4X CA', n, [(n, 'U1', 'U2')], ddr_io('write', 'CA'), DDR_RATE / 2, M_CA)
    for n in [f'DDR_CS0_{ch}', f'DDR_CKE0_{ch}']:
        job('LPDDR4X CS/CKE', n, [(n, 'U1', 'U2')], ddr_io('write', 'CS'), DDR_RATE / 2, M_CA)
    p, q = f'DDR_CK_t_{ch}', f'DDR_CK_c_{ch}'
    job('LPDDR4X CK', p, [(p, 'U1', 'U2'), (q, 'U1', 'U2')], ddr_io('write', 'CK'), DDR_RATE, M_CA)

# HDMI: SoC to the connector J3, ESD diodes D1-D8 on the way. Connector and cable-side jack lumped (l_conn, c_conn).
for base in ['HDMI_TX_D0', 'HDMI_TX_D1', 'HDMI_TX_D2', 'HDMI_TX_CLK']:
    legs = [(base + 'P', 'U1', 'J3'), (base + 'N', 'U1', 'J3')]
    if base == 'HDMI_TX_CLK':
        job('HDMI 1.4 3.4 Gb/s', base, legs, hdmi_io(3400), 680, M_HDMI14)        # 340 MHz clock
        job('HDMI 2.0 5.94 Gb/s', base, legs, hdmi_io(5940), 297, hdmi20_mask(5940))  # 148.5 MHz
    else:
        job('HDMI 1.4 3.4 Gb/s', base, legs, hdmi_io(3400), 3400, M_HDMI14)
        job('HDMI 1.4 3.4 Gb/s, TX source termination on', base, legs, hdmi_io(3400, True), 3400, M_HDMI14)
        job('HDMI 2.0 5.94 Gb/s', base, legs, hdmi_io(5940), 5940, hdmi20_mask(5940))

# PCIe 2.0, SoC <-> Ethernet controller U17 (RTL8111H), AC caps at each transmitter
pcie = [(c, diff_thev(v, r, 50, tr, cp, 0.6)) for c, v, r, tr, cp in (('typ', 1.0, 50, 35, 1.0), ('weak_heavy', 0.8, 60, 50, 1.3), ('strong_light', 1.2, 40, 25, 0.7))]
DE = (0.834, -0.166)   # -3.5 dB de-emphasis
job('PCIe 2.0 SoC -> Ethernet chip, 5 GT/s', 'PCIE20_TX', [(['PCIE20_TXP', 'PCIE20_TXP_C'], 'U1', 'U17'), (['PCIE20_TXN', 'PCIE20_TXN_C'], 'U1', 'U17')],
    pcie, 5000, M_PCIE, extra=dict(series_ref=['C145'], series_ref_n=['C146']), taps=DE)
job('PCIe 2.0 Ethernet chip -> SoC, 5 GT/s', 'PCIE20_RX', [(['ETH_HSOP', 'PCIE20_RXP'], 'U17', 'U1'), (['ETH_HSON', 'PCIE20_RXN'], 'U17', 'U1')],
    pcie, 5000, M_PCIE, extra=dict(series_ref=['C175'], series_ref_n=['C176']), taps=DE)
job('PCIe REFCLK 100 MHz HCSL', 'PCIE20_REFCLK', [('PCIE20_REFCLKP', 'U1', 'U17'), ('PCIE20_REFCLKN', 'U1', 'U17')],
    [(c, dict(current_mode=True, iamp=i, rsrc=50, tr=tr, cpad_tx=1.0, lpkg=1.0, cin=1.0, rterm=None, gamma_src=0.1))
     for c, i, tr in (('typ', 0.0145, 300), ('weak_heavy', 0.0125, 500), ('strong_light', 0.017, 175))], 200, M_REFCLK)

# USB 2.0 high speed. The switch U11 (FSUSB42) is taken as a through connection; its on capacitance (4 pF) and the ESD
# array at each connector (USBLC6-2, 3.5 pF max per line) are added to the load at the far end.
def usb_io(extra_c):
    return [(c, dict(current_mode=True, iamp=0.01778 * f, rsrc=45, tr=tr, cpad_tx=1.5, lpkg=1.0, cin=1.0 + extra_c * k, rterm=45, gamma_src=0.1))
            for c, f, tr, k in (('typ', 1.0, 400, 0.7), ('weak_heavy', 0.9, 600, 1.0), ('strong_light', 1.1, 330, 0.5))]
SW = dict(series_ref=['U11'])
job('USB 2.0 HS SoC -> USB-C (device/OTG path)', 'USB_OTG0>USBC', [(['USB_OTG0_DP', 'USBC_DP'], 'U1', 'J4'), (['USB_OTG0_DM', 'USBC_DM'], 'U1', 'J4')], usb_io(7.5), 480, M_USB, extra=SW)
job('USB 2.0 HS SoC -> hub (host path)', 'USB_OTG0>HUB', [(['USB_OTG0_DP', 'HUB_UP_DP'], 'U1', 'U12'), (['USB_OTG0_DM', 'HUB_UP_DM'], 'U1', 'U12')], usb_io(4.0), 480, M_USB, extra=SW)
for k in (1, 2):
    job('USB 2.0 HS hub -> USB-A port', f'USBA{k}', [(f'USBA{k}_DP', 'U12', 'J5'), (f'USBA{k}_DM', 'U12', 'J5')], usb_io(3.5), 480, M_USB)

# eMMC HS400 (data DDR 400 Mb/s, CLK/DS 200 MHz, CMD 200 Mb/s) at 1.8 V
emmc_w = cmos_io((33, 50, 25), (4.0, 6.0, 2.0), (300, 600, 150))
emmc_r = cmos_io((50, 66, 33), (3.0, 4.0, 2.0), (300, 600, 150))
for n in [f'EMMC_D{i}' for i in range(8)]:
    job('eMMC HS400 write', n, [(n, 'U1', 'U6')], emmc_w, 400, cmos(1.7, 0.65, 0.35, 0.32))
    job('eMMC HS400 read', n, [(n, 'U6', 'U1')], emmc_r, 400, cmos(1.7, 0.65, 0.35, 0.32))
job('eMMC HS400 CLK', 'EMMC_CLK', [('EMMC_CLK', 'U1', 'U6')], emmc_w, 400, cmos(1.7, 0.65, 0.35, 0.40))
job('eMMC HS400 DS', 'EMMC_DS', [('EMMC_DS', 'U6', 'U1')], emmc_r, 400, cmos(1.7, 0.65, 0.35, 0.40))
job('eMMC CMD', 'EMMC_CMD', [('EMMC_CMD', 'U1', 'U6')], emmc_w, 200, cmos(1.7, 0.65, 0.35, 0.44))
job('eMMC CMD', 'EMMC_CMD rd', [('EMMC_CMD', 'U6', 'U1')], emmc_r, 200, cmos(1.7, 0.65, 0.35, 0.44))
# microSD, UHS-I SDR104 at 1.8 V (VCCIO_SD comes from the PMIC and can switch); card lumped at the socket J7
sd_w = cmos_io((33, 50, 25), (10.0, 12.0, 6.0), (300, 600, 150))
for n in ['CM4_SD_CLK', 'CM4_SD_CMD', 'CM4_SD_DAT0', 'CM4_SD_DAT1', 'CM4_SD_DAT2', 'CM4_SD_DAT3']:
    rate = 416 if n == 'CM4_SD_CLK' else 208
    job('microSD SDR104 208 MHz', n, [(n, 'U1', 'J7')], sd_w, rate, cmos(1.7, 0.725, 0.25, 0.46))

# ------------------------------------------------------------------ run
def work(j):
    try:
        legs = j['legs']; extra = j['extra']
        res = engine.run_link(CU, PADS, legs, j['io'], j['rate'], j['mask'], XT, None, extra, j['taps'])
        return dict(iface=j['iface'], label=j['label'], corner=j['corner'], rate=j['rate'], **res)
    except Exception as e:
        return dict(iface=j['iface'], label=j['label'], corner=j['corner'], error=repr(e)[:400], trace=traceback.format_exc()[-800:])

XT = None
def init():
    global XT
    os.environ['FIELD_RO'] = '1'; XT = engine.Xtalk(CU)

if os.environ.get('ONLY'):
    JOBS[:] = [j for j in JOBS if os.environ['ONLY'] in j['iface']]; NAME = NAME + '-' + os.environ.get('TAG', 'only')
if __name__ == '__main__':
    t0 = time.time()
    # warm the field-solver cache single-process (workers only read it)
    init(); os.environ.pop('FIELD_RO')
    seen = set()
    for j in JOBS:
        key = (j['label'], json.dumps(j['legs']))
        if key in seen: continue
        seen.add(key)
        for k, (net, s, d) in enumerate(j['legs']):
            chain = net if isinstance(net, list) else [net]
            for q, nn in enumerate(chain):
                partner = j['legs'][1 - k][0] if len(j['legs']) == 2 else None
                if isinstance(partner, list): partner = partner[q]
                engine.Leg(CU, PADS, nn, 'w', partner).spice(2.5e9)
                XT.leg_noise(nn, set(), 0.1)
    print(f'cache warm {time.time() - t0:.0f}s, {len(JOBS)} simulations', flush=True)
    if WORKERS == 1:
        res = [work(j) for j in JOBS]
    else:
        with concurrent.futures.ProcessPoolExecutor(WORKERS, initializer=init) as ex:
            res = list(ex.map(work, JOBS, chunksize=2))
    out = dict(seconds=round(time.time() - t0), results=res)
    os.makedirs(os.path.join(D, 'results'), exist_ok=True)
    json.dump(out, open(os.path.join(D, 'results', NAME + '.json'), 'w'), indent=1, default=float)
    by = {}
    for r in res: by.setdefault(r['iface'], []).append(r)
    for k, rs in by.items():
        errs = [r for r in rs if 'error' in r]; ok = [r for r in rs if 'error' not in r]
        worst = min(ok, key=lambda r: r['mask_margin_mV']) if ok else None
        v = 'ERROR' if errs else ('PASS' if all(r['pass_'] for r in ok) else 'FAIL')
        print(f"{v:5s} {k:45s} n={len(rs):3d} worst {worst['label']} {worst['corner']} margin {worst['mask_margin_mV']:.0f} mV" if worst else f"{v} {k} {errs[0]['error']}")
    print(f'total {time.time() - t0:.0f}s')
