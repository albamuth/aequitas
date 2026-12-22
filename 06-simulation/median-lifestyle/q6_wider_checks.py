"""Checks D2-D6 of DECLARED_WIDER.md against q6_wider_result.json. Run: python q6_wider_checks.py"""
import json
import os

import numpy as np

from q6_wider import OLD_POP, WANTED, REGION_NAME, gap_rule, CACHE

o = json.load(open(CACHE))
hpk = lambda c: o[c]["AIC_HOURS"] / o[c]["spend_eur"] * 1000
med = float(np.median([hpk(c) for c in OLD_POP]))
print(f"23-nation median h per 1000 EUR {med:.1f}; Ireland {hpk('IE'):.1f}; ratio {hpk('IE') / med:.2f}  (D6 line: 1.5)")
print(f"spend per person, EUR: IE {o['IE']['spend_eur']:.0f}  US {o['US']['spend_eur']:.0f}  DE {o['DE']['spend_eur']:.0f}  "
      f"median of 23 {np.median([o[c]['spend_eur'] for c in OLD_POP]):.0f}")
g = gap_rule(o)
flagged = [c for c, f in g["flags"].items() if f["gap"]]
low = [c for c, f in g["flags"].items() if f["share_low"]]
print(f"D5: rule flags {len(flagged)} of 49: {flagged}; shop-share second look flags {low}")
cs = [c for c in o if not c.startswith("_") and c not in REGION_NAME]
v = {c: o[c]["AIC_HOURS"] for c in cs}
print(f"D4: 44 nations max/min = {max(v.values()) / min(v.values()):.2f}  ({max(v, key=v.get)} {max(v.values()):.0f} / {min(v, key=v.get)} {min(v.values()):.0f})")
v2 = {c: x for c, x in v.items() if c != "LU"}
print(f"    without LU: {max(v2.values()) / min(v2.values()):.2f} ({max(v2, key=v2.get)})")
w = {c: o[c]["AIC_HOURS"] for c in WANTED}
print(f"D3: 8 named max/min = {max(w.values()) / min(w.values()):.2f}  ({max(w, key=w.get)} {max(w.values()):.0f} / {min(w, key=w.get)} {min(w.values()):.0f})")
print(f"D2: India AIC_HOURS {o['IN']['AIC_HOURS']:.0f}  (declared 250-800)")
ie = o["IE"]
tot = ie["AIC_HOURS"]
hp = ie["top_products"][0]["h"]
print(f"IE domestic-staff product: {hp:.0f} h = {hp / tot:.0%} of {tot:.0f}; without it IE = {tot - hp:.0f}")
print("rank of IE without that product among the 23:",
      sorted([o[c]['AIC_HOURS'] - (hp if c == 'IE' else 0) for c in OLD_POP], reverse=True).index(tot - hp) + 1)
dom = [(c, o[c]) for c in OLD_POP]
