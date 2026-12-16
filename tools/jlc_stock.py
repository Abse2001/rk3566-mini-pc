"""Stock and price of every part in the BOM on JLCPCB's public parts library (the same search the website's parts
page uses; no account needed). Writes work/jlc-stock.json and prints parts that are short or not found.
Usage: python3 tools/jlc_stock.py [boards]"""
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = "https://jlcpcb.com/api/overseas-pcb-order/v1/shoppingCart/smtGood/selectSmtComponentList"
boards = int(sys.argv[1]) if len(sys.argv) > 1 else 5


def bom_parts():
    """LCSC number -> quantity, description and references, from the netlist and the part roles."""
    nl = json.loads((ROOT / "source/design/netlist.json").read_text())
    roles = json.loads((ROOT / "source/design/roles.json").read_text())
    out = {}
    for c in nl["components"]:
        r = roles.get(c["role"], {})
        if r.get("lcsc"):
            b = out.setdefault(r["lcsc"], dict(qty=0, desc=r.get("mpn") or r.get("import") or f"{c['role']} {c.get('value', '')}", refs=[]))
            b["qty"] += 1
            b["refs"].append(c["ref"])
    return out


bom = bom_parts()


def look(code):
    body = json.dumps(dict(keyword=code, currentPage=1, pageSize=10, searchSource="search")).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    for k in range(4):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=30))
            break
        except Exception:
            time.sleep(2 ** k)
    else:
        return None
    for it in (d.get("data") or {}).get("componentPageInfo", {}).get("list") or []:
        if it.get("componentCode") == code:
            return it
    return None


out, short = {}, []
for code, b in bom.items():
    it = look(code)
    need = b["qty"] * boards
    if it is None:
        out[code] = dict(b, found=False)
        short.append((code, b["desc"], "not found"))
        continue
    price = (it.get("componentPrices") or [{}])[0].get("productPrice")
    out[code] = dict(b, found=True, stock=it.get("stockCount"), library=it.get("componentLibraryType"), mpn=it.get("componentModelEn"),
                     package=it.get("componentSpecificationEn"), price=price)
    if (it.get("stockCount") or 0) < need:
        short.append((code, b["desc"], f"stock {it.get('stockCount')} < {need} needed"))
    time.sleep(0.3)
(ROOT / "work/jlc-stock.json").write_text(json.dumps(out, indent=1))
print(f"{len(out)} parts checked for {boards} boards; {sum(1 for v in out.values() if v.get('library') == 'expand')} extended, "
      f"{sum(1 for v in out.values() if v.get('library') == 'base')} basic")
for s in short:
    print("  SHORT", *s)
