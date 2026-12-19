#!/usr/bin/env python3
"""
categories.py -- group the 200 rows of world_hours_result.json into the
categories of essentials that the author named on 2026-12-18.

It reads the cache only (no EXIOBASE parse). Every group is a list of product
numbers, and a test checks the name of the first and last product of each group,
so a wrong number cannot pass unseen.

WORKED  hours worked in the industries of the group.
BOUGHT  hours behind the group's products when a final buyer gets them, with
        the supply chain. For goods, a share of wholesale and retail hours is
        added, by the group's share of final spending on goods.

Run:  python categories.py
      python categories.py --test
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PWT = "--pwt" in sys.argv          # use the hours with paid leave taken out (hours_per_worker.py)
SUF = "_pwt" if PWT else ""
O = json.load(open(os.path.join(HERE, f"world_hours{SUF}_result.json")))
R = lambda a, b: list(range(a, b + 1))
WORLD_POP_BN = 8.0     # FAO, 2023 press statement: "currently 8 billion"

# name: (product numbers, name fragment of the first, name fragment of the last)
GROUPS = {
    "Food: farms":                   (R(1, 6) + R(8, 14), "Paddy rice", "Raw milk"),
    "Food: fishing":                 ([19], "Fish and other fishing", "Fish and other fishing"),
    "Food: manufacture":             (R(43, 53), "Products of meat cattle", "Fish products"),
    "Food: hotels and restaurants":  ([156], "Hotel and restaurant", "Hotel and restaurant"),
    "Clothing: fibres and wool":     ([7, 15], "Plant-based fibers", "Wool"),
    "Clothing: textiles, apparel, leather": (R(55, 57), "Textiles", "Leather"),
    "Buildings: construction, all kinds": ([150, 151], "Construction work", "Secondary construction material"),
    "Buildings: real estate services": ([168], "Real estate services", "Real estate services"),
    "Water: collected, purified, distributed": ([149], "Collected and purified water", "Collected and purified water"),
    "Sanitation: waste and sewage treatment": (R(176, 195), "Food waste for treatment: incineration", "Wood waste for treatment: landfill"),
    "Health and social work":        ([175], "Health and social work", "Health and social work"),
    "Education":                     ([174], "Education services", "Education services"),
    "Transport: services":           (R(157, 163), "Railway transportation", "Supporting and auxiliary transport"),
    "Transport: vehicles made":      ([123, 124], "Motor vehicles", "Other transport equipment"),
    "Transport: vehicle sale, repair, fuel retail": ([152, 153], "Sale, maintenance, repair of motor vehicles", "Retail trade services of motor fuel"),
    "Energy: coal, oil, gas extraction": (R(20, 32), "Anthracite", "Uranium and thorium"),
    "Energy: refining and fuels":    (R(64, 85) + R(91, 95), "Coke Oven Coke", "Other Liquid Biofuels"),
    "Energy: electricity, gas, heat": (R(128, 148), "Electricity by coal", "Steam and hot water"),
    "Mining: ores, stone, minerals": (R(33, 42), "Iron ores", "Chemical and fertilizer minerals"),
    "Forestry and wood":             ([18, 58, 59], "Products of forestry", "Wood material for treatment"),
    "Materials: paper, chemicals, plastics, glass, cement, metals": (
        R(60, 62) + R(86, 90) + R(96, 117), "Pulp", "Fabricated metal products"),
    "Machines, electronics, furniture, other goods": (
        R(118, 122) + R(125, 127), "Machinery and equipment", "Bottles for treatment"),
    "Tobacco; printed matter":       ([54, 63], "Tobacco products", "Printed matter"),
    "Wholesale and retail trade":    ([154, 155], "Wholesale trade", "Retail  trade"),
    "Post and telecommunication; computer services": ([164, 170], "Post and telecommunication", "Computer and related"),
    "Finance, insurance, renting":   (R(165, 167) + [169], "Financial intermediation", "Renting services"),
    "Research; other business services": ([171, 172], "Research and development", "Other business services"),
    "Public administration and defence": ([173], "Public administration and defence", "Public administration and defence"),
    "Recreation, membership bodies, other services, household staff": (
        R(196, 200), "Membership organisation", "Extra-territorial"),
    "Manure (no hours)":             ([16, 17], "Manure", "Manure"),
}
TRADE = [154, 155]
GOODS = set(R(1, 149))

W = O["worked"]
if PWT:
    B = [sum(v[i] for v in O["bought_by_buyer_region"].values()) for i in range(200)]
    E = [sum(v[i] for v in O["final_demand_eur_by_buyer_region"].values()) for i in range(200)]
else:
    B = [sum(r) for r in O["bought"]]
    E = [sum(r) for r in O["final_demand_eur"]]
s = lambda prods, X: sum(X[p - 1] for p in prods)


def table():
    tot = sum(W)
    trade_b = s(TRADE, B)
    goods_e = s(sorted(GOODS), E)
    rows = []
    for name, (prods, _, _) in GROUPS.items():
        g = [p for p in prods if p in GOODS]
        add = trade_b * s(g, E) / goods_e if g else 0.0
        b = s(prods, B)
        if name == "Wholesale and retail trade":
            b = 0.0                      # shared out to the goods rows
        rows.append((name, s(prods, W), b + add))
    return tot, rows


def show():
    tot, rows = table()
    print(f"world hours, 2022: {tot / 1e6:.3f} trillion; "
          f"{tot * 1e6 / (WORLD_POP_BN * 1e9):.0f} hours a person at {WORLD_POP_BN} billion people")
    print(f"\n{'group':<64}{'worked':>9}{'%':>6}{'bought':>9}{'%':>6}{'h/person':>9}")
    sw = sb = 0.0
    for name, w, b in rows:
        sw += w
        sb += b
        print(f"{name[:63]:<64}{w / 1e3:9.1f}{100 * w / tot:6.1f}{b / 1e3:9.1f}{100 * b / tot:6.1f}"
              f"{b * 1e6 / (WORLD_POP_BN * 1e9):9.1f}")
    print(f"{'sum':<64}{sw / 1e3:9.1f}{100 * sw / tot:6.1f}{sb / 1e3:9.1f}{100 * sb / tot:6.1f}")


def test():
    bad = 0
    names = O["products"]
    seen = []
    for name, (prods, first, last) in GROUPS.items():
        seen += prods
        if not names[prods[0] - 1].startswith(first):
            bad += 1
            print("FAIL first", name, names[prods[0] - 1])
        if not names[prods[-1] - 1].startswith(last):
            bad += 1
            print("FAIL last", name, names[prods[-1] - 1])
    if sorted(seen) != list(range(1, 201)):
        bad += 1
        missing = sorted(set(range(1, 201)) - set(seen))
        twice = sorted({p for p in seen if seen.count(p) > 1})
        print("FAIL cover: missing", missing, "twice", twice)
    tot, rows = table()
    if abs(sum(r[1] for r in rows) - tot) / tot > 1e-9:
        bad += 1
        print("FAIL worked rows do not add to the total")
    if abs(sum(r[2] for r in rows) - tot) / tot > 1e-3:
        bad += 1
        print("FAIL bought rows do not add to the total", sum(r[2] for r in rows), tot)
    print("pass" if not bad else f"{bad} failures")
    return bad


if __name__ == "__main__":
    if "--test" in sys.argv:
        raise SystemExit(1 if test() else 0)
    show()
