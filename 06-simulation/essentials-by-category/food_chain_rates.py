#!/usr/bin/env python3
"""
food_chain_rates.py -- crop hours for each million kilocalories, by region, in
two counts: farm hours alone, and farm hours with every supplier (machines,
fuel, fertiliser, transport to the farm).

Reads world_hours_result.json and food_hours_per_kcal_result.json. Run those
two scripts first.

Run:  python food_chain_rates.py
      python food_chain_rates.py --test      # K4, K5
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PWT = "--pwt" in sys.argv          # use the hours with paid leave taken out (hours_per_worker.py)
SUF = "_pwt" if PWT else ""
O = json.load(open(os.path.join(HERE, f"world_hours{SUF}_result.json")))
R = json.load(open(os.path.join(HERE, f"food_hours_per_kcal{SUF}_result.json")))
OUT = os.path.join(HERE, f"food_chain_rates{SUF}_result.json")
FOOD_CROPS = ["Paddy rice", "Wheat", "Cereal grains nec", "Vegetables, fruit, nuts",
              "Oil seeds", "Sugar cane, sugar beet"]
IDX = [O["products"].index(p) for p in FOOD_CROPS]
POP = 8.0e9
NEED = R["need_kcal_a_year"]
NAMES = {"IN": "India", "WF": "Rest of Africa", "CN": "China", "WA": "Rest of Asia and Pacific",
         "ID": "Indonesia", "WL": "Rest of America", "WM": "Rest of Middle East", "BR": "Brazil",
         "RU": "Russia", "WE": "Rest of Europe", "FR": "France", "DE": "Germany", "CA": "Canada",
         "AU": "Australia", "US": "United States (farm hours doubtful)"}


def build():
    out = {}
    for reg in O["worked_by_region"]:
        w = sum(O["worked_by_region"][reg][i] for i in IDX) * 1e6
        c = sum(O["chain_by_region"][reg][i] for i in IDX) * 1e6
        k = R["by_region"][reg]["kcal"]
        ok = k[0] > 0
        out[reg] = dict(farm_hours=w, chain_hours=c, kcal=k,
                        farm_rate=w / (k[1] / 1e6) if ok else None,
                        chain_rate=c / (k[1] / 1e6) if ok else None,
                        chain_band=[c / (k[2] / 1e6), c / (k[0] / 1e6)] if ok else None)
    tw = sum(v["farm_hours"] for v in out.values())
    tc = sum(v["chain_hours"] for v in out.values())
    K = R["world_all"]["kcal"]
    out["WORLD"] = dict(farm_hours=tw, chain_hours=tc, kcal=K, farm_rate=tw / (K[1] / 1e6),
                        chain_rate=tc / (K[1] / 1e6), chain_band=[tc / (K[2] / 1e6), tc / (K[0] / 1e6)])
    json.dump(out, open(OUT, "w"), indent=1)
    return out


def show(out):
    person = NEED / POP / 1e6
    print(f"one person needs {person:.3f} million kcal a year; the world needs {NEED:.3e} kcal")
    print(f"{'region':<38}{'farm bn h':>10}{'with suppliers':>15}{'ratio':>7}{'h / M kcal':>11}{'band':>14}{'h a person a year':>19}{'whole need, bn h':>18}")
    for reg in list(NAMES) + ["WORLD"]:
        v = out[reg]
        print(f"{NAMES.get(reg, 'World'):<38}{v['farm_hours'] / 1e9:10.2f}{v['chain_hours'] / 1e9:15.2f}"
              f"{v['chain_hours'] / v['farm_hours']:7.2f}{v['chain_rate']:11.2f}"
              f"{v['chain_band'][0]:7.1f}-{v['chain_band'][1]:<6.1f}{person * v['chain_rate']:19.1f}"
              f"{NEED / 1e6 * v['chain_rate'] / 1e9:18.0f}")


def test(out):
    bad = 0
    f = out["FR"]["chain_hours"] / out["FR"]["farm_hours"]
    i = out["IN"]["chain_hours"] / out["IN"]["farm_hours"]
    print(("pass" if f >= 2 else "FAIL"), f"K4: France {f:.2f}")
    print(("pass" if i < 1.3 else "FAIL"), f"K5: India {i:.2f}")
    return (f < 2) + (i >= 1.3)


if __name__ == "__main__":
    o = build()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o) else 0)
    show(o)
