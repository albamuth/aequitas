#!/usr/bin/env python3
"""
hours_by_buyer.py -- paid hours behind what the people of each region get, by
category, for each person each year (EXIOBASE 3, 2022).

"Get" means everything the region's final buyers buy: households, government and
investment. Shop and wholesale hours are shared to goods by spending.

Run:  python -I hours_by_buyer.py
      python -I hours_by_buyer.py --test     # P1 to P4
      python -I hours_by_buyer.py --pwt          # with the hours a worker of the national
      python -I hours_by_buyer.py --pwt --test   # accounts (hours_per_worker.py); P1, L5, L6
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from food_hours_by_line import load, NAMES          # noqa: E402

PWT = "--pwt" in sys.argv
TAG = "_pwt" if PWT else ""
O = json.load(open(os.path.join(HERE, "world_hours_pwt_result.json" if PWT else "world_hours_result.json")))
OUT = os.path.join(HERE, f"hours_by_buyer{TAG}_result.json")
R = lambda a, b: list(range(a, b + 1))
CATS = {
    "Food": R(1, 6) + R(8, 14) + [19] + R(43, 53),
    "Hotels and restaurants": [156],
    "Clothing": [7, 15] + R(55, 57),
    "Buildings and construction": [150, 151, 168],
    "Water and sanitation": [149] + R(176, 195),
    "Health and social work": [175],
    "Education": [174],
    "Transport": R(157, 163) + [123, 124, 152, 153],
    "Energy": R(20, 32) + R(64, 85) + R(91, 95) + R(128, 148),
    "Materials": R(33, 42) + [18, 58, 59] + R(60, 62) + R(86, 90) + R(96, 117),
    "Household goods, machines, electronics": R(118, 122) + R(125, 127) + [54, 63],
    "Communication": [164, 170],
    "Public administration and defence": [173],
    "Finance, business services": R(165, 167) + [169, 171, 172],
    "Recreation and other services": R(196, 200),
    "Manure": [16, 17],
}
TRADE = [154, 155]
# World population in 2022: the "World" row of the FAO food balance sheets (item 2501,
# https://www.fao.org/faostat/en/#data/FBS). The rows that give each region its
# population add to 7,903 million, because the FAO has no row for some countries.
# The hours cover the whole world, so the world column divides by the whole world.
WORLD_PEOPLE = 7992935200
GOODS = set(R(1, 149))
EU27 = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT",
        "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]


def run():
    _, _, pop, _, _ = load()
    regions = list(O["bought_by_buyer_region"].keys())
    res = {}
    for r in regions:
        b = O["bought_by_buyer_region"][r]
        e = O["final_demand_eur_by_buyer_region"][r]
        tb = sum(b[p - 1] for p in TRADE)
        ge = sum(e[p - 1] for p in GOODS)
        row = {}
        for c, prods in CATS.items():
            g = [p for p in prods if p in GOODS]
            add = tb * sum(e[p - 1] for p in g) / ge if (g and ge > 0) else 0.0
            row[c] = (sum(b[p - 1] for p in prods) + add) * 1e6
        res[r] = dict(hours=row, total=sum(row.values()), population=pop.get(r, 0.0),
                      raw_total=sum(b) * 1e6, worked=sum(O["worked_by_region"][r]) * 1e6)
    out = dict(regions=res, world_total=sum(O["worked"]) * 1e6, cats=list(CATS))
    json.dump(out, open(OUT, "w"), indent=1)
    return out


def group(o, regs):
    pop = sum(o["regions"][r]["population"] for r in regs)
    if len(regs) == len(o["regions"]):
        pop = WORLD_PEOPLE
    h = {c: sum(o["regions"][r]["hours"][c] for r in regs) for c in o["cats"]}
    return pop, h


def show(o):
    groups = {"United States": ["US"], "European Union": EU27, "Germany": ["DE"], "Japan": ["JP"],
              "China": ["CN"], "Brazil": ["BR"], "Indonesia": ["ID"], "India": ["IN"],
              "Rest of Africa": ["WF"], "World": list(o["regions"])}
    cats = [c for c in o["cats"] if c != "Manure"]
    print("HOURS OF PAID WORK BEHIND WHAT ONE PERSON GETS IN A YEAR")
    print(f"{'category':<40}" + "".join(f"{g[:13]:>14}" for g in groups))
    tot = {g: 0.0 for g in groups}
    for c in cats:
        line = f"{c:<40}"
        for g, regs in groups.items():
            pop, h = group(o, regs)
            line += f"{h[c] / pop:14.0f}"
            tot[g] += h[c] / pop
        print(line)
    print(f"{'ALL':<40}" + "".join(f"{tot[g]:14.0f}" for g in groups))
    works = {g: sum(o["regions"][r]["worked"] for r in regs) / group(o, regs)[0] for g, regs in groups.items()}
    print(f"{'worked in the region, for each person':<40}" + "".join(f"{works[g]:14.0f}" for g in groups))
    print(f"{'gets / works':<40}" + "".join(f"{tot[g] / works[g]:14.2f}" for g in groups))
    abroad = {}
    if "worked_in_row_for_buyers_in_column" in O:
        rl = O["region_list"]
        H = O["worked_in_row_for_buyers_in_column"]
        for g, regs in groups.items():
            cols = [rl.index(r) for r in regs]
            gets = sum(H[i][j] for i in range(len(rl)) for j in cols)
            home = sum(H[i][j] for i in cols for j in cols)
            abroad[g] = 1 - home / gets
        print(f"{'share of it worked outside the region':<40}" + "".join(f"{100 * abroad[g]:13.0f}%" for g in groups))
    print(f"{'population, millions':<40}" + "".join(f"{group(o, regs)[0] / 1e6:14.0f}" for regs in groups.values()))
    json.dump({g: dict(population=group(o, regs)[0], gets=tot[g], works=works[g], worked_outside=abroad.get(g),
                       per_person={c: group(o, regs)[1][c] / group(o, regs)[0] for c in cats})
               for g, regs in groups.items()}, open(os.path.join(HERE, f"hours_by_buyer{TAG}_groups.json"), "w"), indent=1)


def test(o):
    bad = 0

    def chk(name, ok, msg):
        nonlocal bad
        print(("pass " if ok else "FAIL ") + name + ": " + msg)
        bad += (not ok)
    s = sum(r["total"] for r in o["regions"].values())
    chk("P1", abs(s - o["world_total"]) / o["world_total"] <= 0.001, f"{s / 1e9:.1f} against {o['world_total'] / 1e9:.1f}")
    us = o["regions"]["US"]
    if PWT:
        de = o["regions"]["DE"]
        chk("L5", 1.75 <= us["total"] / us["worked"] <= 2.10, f"United States gets / works {us['total'] / us['worked']:.2f}")
        chk("L6", 1.75 <= de["total"] / de["worked"] <= 2.20, f"Germany gets / works {de['total'] / de['worked']:.2f}")
        return bad
    chk("P2", 1398 <= us["total"] / us["population"] <= 2100, f"{us['total'] / us['population']:.0f}")
    ind = o["regions"]["IN"]
    a = us["hours"]["Clothing"] / us["population"]
    b = ind["hours"]["Clothing"] / ind["population"]
    chk("P3", a >= 2 * b, f"United States {a:.0f}, India {b:.0f}")
    pop = sum(r["population"] for r in o["regions"].values())
    chk("P4", abs(pop - WORLD_PEOPLE) / WORLD_PEOPLE <= 0.01,
        f"{pop / 1e6:.0f} million in the regions' rows, {WORLD_PEOPLE / 1e6:.0f} million in the world row")
    return bad


if __name__ == "__main__":
    o = run()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o) else 0)
    show(o)
