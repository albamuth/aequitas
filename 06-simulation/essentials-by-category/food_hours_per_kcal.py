#!/usr/bin/env python3
"""
food_hours_per_kcal.py -- hours of crop farm work for each million kilocalories
of crops grown, by region (EXIOBASE 3, 2022).

Hours:  world_hours_result.json (run world_hours.py first).
Tonnes: the table's material account, 10 food crop classes.
Energy: FAO Food Balance Sheets handbook, annex I, kcal in 100 g "as purchased".
        Each class has three values: (lowest raw crop, FAO's generic row for the
        class, highest raw crop). The generic row is the middle.

Run:  python food_hours_per_kcal.py
      python food_hours_per_kcal.py --test     # K1, K2, K3
"""
from __future__ import annotations

import io
import json
import os
import sys
import zipfile

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
ZIP = os.path.join(SIM, "data", "exiobase", "IOT_2022_pxp.zip")
PWT = "--pwt" in sys.argv          # use the hours with paid leave taken out (hours_per_worker.py)
SUF = "_pwt" if PWT else ""
O = json.load(open(os.path.join(HERE, f"world_hours{SUF}_result.json")))
OUT = os.path.join(HERE, f"food_hours_per_kcal{SUF}_result.json")

NEED_KCAL_DAY = 2353      # Berners-Lee and others 2018, read in a news report only
WORLD_POP = 8.0e9         # FAO press statement, 2023
PRE = "Domestic Extraction Used - Primary Crops - "

# class: (product name in the table, low, middle, high) in kcal per 100 g, with
# the FAO rows they come from.
CLASSES = {
    "Rice":              ("Paddy rice", 280, 280, 280),            # rice paddy
    "Wheat":             ("Wheat", 334, 334, 334),                 # wheat
    "Cereals n.e.c.":    ("Cereal grains nec", 319, 340, 385),     # rye; cereals nes; oats
    "Roots and tubers":  ("Vegetables, fruit, nuts", 67, 91, 109), # potatoes; roots, tubers nes; cassava
    "Pulses":            ("Vegetables, fruit, nuts", 325, 340, 390),  # vetches; pulses nes; lupins
    "Nuts":              ("Vegetables, fruit, nuts", 158, 262, 349),  # chestnuts; nuts nes; kolanuts
    "Vegetables":        ("Vegetables, fruit, nuts", 9, 22, 130),  # cauliflower; vegetables nes fresh; garlic
    "Fruits":            ("Vegetables, fruit, nuts", 15, 45, 119), # lemons and limes; fruit nes fresh; avocados
    "Oil bearing crops": ("Oil seeds", 158, 387, 579),             # oil palm fruit; oilseeds nes; karite nuts
    "Sugar crops":       ("Sugar cane, sugar beet", 30, 30, 70),   # sugar cane; sugar cane (no generic raw row); sugar beets
}
CEREALS = ["Paddy rice", "Wheat", "Cereal grains nec"]
FOOD_CROPS = CEREALS + ["Vegetables, fruit, nuts", "Oil seeds", "Sugar cane, sugar beet"]
NAMES = {"IN": "India", "CN": "China", "US": "United States", "ID": "Indonesia", "BR": "Brazil",
         "WF": "Rest of Africa", "WA": "Rest of Asia and Pacific", "WL": "Rest of America",
         "WM": "Rest of Middle East", "WE": "Rest of Europe", "DE": "Germany", "FR": "France",
         "RU": "Russia", "MX": "Mexico", "TR": "Turkey", "JP": "Japan", "ZA": "South Africa",
         "AU": "Australia", "CA": "Canada", "KR": "South Korea", "PL": "Poland", "ES": "Spain",
         "IT": "Italy", "GB": "United Kingdom"}


def build():
    z = zipfile.ZipFile(ZIP)
    F = pd.read_csv(io.BytesIO(z.read("material/F.txt")), sep="\t", header=[0, 1], index_col=0)
    prods = O["products"]
    pidx = {p: i for i, p in enumerate(prods)}
    regions = list(O["worked_by_region"].keys())
    # kcal[region][product] = [low, mid, high]; tonnes[region][product]
    kcal = {r: {p: [0.0, 0.0, 0.0] for p in FOOD_CROPS} for r in regions}
    tonnes = {r: {p: 0.0 for p in FOOD_CROPS} for r in regions}
    stray = 0.0
    total_t = 0.0
    for cls, (prod, lo, mid, hi) in CLASSES.items():
        row = F.loc[PRE + cls]
        for (r, sec), kt in row.items():
            if kt == 0:
                continue
            total_t += kt
            if sec != prod:
                stray += kt
                continue
            t = kt * 1e3                                   # tonnes
            tonnes[r][prod] += t
            for j, f in enumerate((lo, mid, hi)):
                kcal[r][prod][j] += t * f * 1e4            # kcal per tonne = f * 10,000
    hours = {r: {p: O["worked_by_region"][r][pidx[p]] * 1e6 for p in FOOD_CROPS} for r in regions}
    return regions, tonnes, kcal, hours, stray / total_t


def rate(h, k):
    """hours for each million kilocalories"""
    return h / (k / 1e6) if k > 0 else float("nan")


def summarise():
    regions, tonnes, kcal, hours, stray = build()
    res = dict(stray_share=stray, world={}, by_region={}, cereals_by_region={})
    need = NEED_KCAL_DAY * 365 * WORLD_POP
    res["need_kcal_a_year"] = need
    # world, by product
    for p in FOOD_CROPS:
        h = sum(hours[r][p] for r in regions)
        k = [sum(kcal[r][p][j] for r in regions) for j in range(3)]
        t = sum(tonnes[r][p] for r in regions)
        res["world"][p] = dict(tonnes=t, kcal=k, hours=h, rate_mid=rate(h, k[1]),
                               rate_band=[rate(h, k[2]), rate(h, k[0])])
    H = sum(v["hours"] for v in res["world"].values())
    K = [sum(v["kcal"][j] for v in res["world"].values()) for j in range(3)]
    res["world_all"] = dict(hours=H, kcal=K, rate_mid=rate(H, K[1]), rate_band=[rate(H, K[2]), rate(H, K[0])])
    # uncovered cells
    orphan_t = 0.0
    for r in regions:
        for p in FOOD_CROPS:
            if tonnes[r][p] > 0 and hours[r][p] == 0:
                orphan_t += tonnes[r][p]
    res["tonnes_without_hours_share"] = orphan_t / sum(v["tonnes"] for v in res["world"].values())
    for r in regions:
        h = sum(hours[r][p] for p in FOOD_CROPS)
        k = [sum(kcal[r][p][j] for p in FOOD_CROPS) for j in range(3)]
        hc = sum(hours[r][p] for p in CEREALS)
        kc = sum(kcal[r][p][1] for p in CEREALS)
        res["by_region"][r] = dict(hours=h, kcal=k, rate_mid=rate(h, k[1]),
                                   rate_band=[rate(h, k[2]), rate(h, k[0])])
        res["cereals_by_region"][r] = dict(hours=hc, kcal=kc, rate=rate(hc, kc))
    json.dump(res, open(OUT, "w"), indent=1)
    return res


def show(res):
    need = res["need_kcal_a_year"]
    wa = res["world_all"]
    print(f"need: {NEED_KCAL_DAY} kcal x 365 x {WORLD_POP / 1e9:.1f} billion = {need:.3e} kcal a year")
    print(f"food crops grown, kcal a year: low {wa['kcal'][0]:.3e}  middle {wa['kcal'][1]:.3e}  high {wa['kcal'][2]:.3e}")
    print(f"grown / need: low {wa['kcal'][0] / need:.2f}  middle {wa['kcal'][1] / need:.2f}  high {wa['kcal'][2] / need:.2f}")
    print(f"crop farm hours: {wa['hours'] / 1e9:.1f} billion; "
          f"hours for each million kcal: middle {wa['rate_mid']:.1f} (band {wa['rate_band'][0]:.1f} to {wa['rate_band'][1]:.1f})")
    person = NEED_KCAL_DAY * 365 / 1e6
    print(f"one person needs {person:.3f} million kcal a year -> {person * wa['rate_mid']:.1f} crop farm hours a year at the world rate")
    print(f"the whole need at the world rate: {need / 1e6 * wa['rate_mid'] / 1e9:.0f} billion hours")
    print(f"crop tonnes filed under another product: {100 * res['stray_share']:.2f}%; "
          f"tonnes in cells with no hours: {100 * res['tonnes_without_hours_share']:.2f}%")
    print(f"\nWORLD, by crop product\n{'product':<26}{'bn t':>7}{'kcal mid':>11}{'bn h':>8}{'h/M kcal':>10}{'band':>16}")
    for p, v in res["world"].items():
        print(f"{p:<26}{v['tonnes'] / 1e9:7.2f}{v['kcal'][1]:11.2e}{v['hours'] / 1e9:8.1f}{v['rate_mid']:10.1f}"
              f"{v['rate_band'][0]:8.1f}-{v['rate_band'][1]:<7.1f}")
    print(f"\nBY REGION, all food crops (largest by hours first)\n{'region':<26}{'bn h':>8}{'% h':>6}{'kcal mid':>11}{'% kcal':>7}{'h/M kcal':>10}{'band':>18}{'cereals h/M kcal':>18}")
    H = wa["hours"]; K = wa["kcal"][1]
    rows = sorted(res["by_region"].items(), key=lambda kv: -kv[1]["hours"])
    for r, v in rows[:14]:
        c = res["cereals_by_region"][r]
        print(f"{NAMES.get(r, r):<26}{v['hours'] / 1e9:8.1f}{100 * v['hours'] / H:6.1f}{v['kcal'][1]:11.2e}{100 * v['kcal'][1] / K:7.1f}"
              f"{v['rate_mid']:10.1f}{v['rate_band'][0]:9.1f}-{v['rate_band'][1]:<8.1f}{c['rate']:18.2f}")
    print("\nLARGEST BY KILOCALORIES")
    rows = sorted(res["by_region"].items(), key=lambda kv: -kv[1]["kcal"][1])
    for r, v in rows[:14]:
        c = res["cereals_by_region"][r]
        print(f"{NAMES.get(r, r):<26}{v['hours'] / 1e9:8.1f}{100 * v['hours'] / H:6.1f}{v['kcal'][1]:11.2e}{100 * v['kcal'][1] / K:7.1f}"
              f"{v['rate_mid']:10.2f}{v['rate_band'][0]:9.2f}-{v['rate_band'][1]:<8.2f}{c['rate']:18.2f}")
    print("\nTHE WHOLE NEED, IF ALL OF IT WERE GROWN AT ONE REGION'S RATE (billion hours; hours a person)")
    for r in ["IN", "WF", "WA", "CN", "ID", "BR", "WL", "RU", "DE", "FR", "US"]:
        v = res["by_region"][r]
        hrs = need / 1e6 * v["rate_mid"]
        print(f"{NAMES.get(r, r):<26}{hrs / 1e9:10.1f}{hrs / WORLD_POP:10.2f}")


def test(res):
    bad = 0
    k = res["world_all"]["kcal"][1]
    if not 9.46e15 <= k <= 2.0e16:
        bad += 1; print(f"FAIL K1: {k:.3e}")
    else:
        print(f"pass K1: {k:.3e}")
    ri = res["cereals_by_region"]["IN"]["rate"]; ru = res["cereals_by_region"]["US"]["rate"]
    if ri >= 20 * ru:
        print(f"pass K2: India {ri:.2f}, United States {ru:.3f}, ratio {ri / ru:.0f}")
    else:
        bad += 1; print(f"FAIL K2: India {ri:.2f}, United States {ru:.3f}, ratio {ri / ru:.1f}")
    s = res["tonnes_without_hours_share"] + res["stray_share"]
    if s <= 0.05:
        print(f"pass K3: {100 * s:.2f}% of tonnes uncovered")
    else:
        bad += 1; print(f"FAIL K3: {100 * s:.2f}% of tonnes uncovered")
    return bad


if __name__ == "__main__":
    r = summarise()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(r) else 0)
    show(r)
