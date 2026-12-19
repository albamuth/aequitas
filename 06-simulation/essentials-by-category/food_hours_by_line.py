#!/usr/bin/env python3
"""
food_hours_by_line.py -- work hours on each line of the food balance, 2022.

Crop hours (with suppliers) of each region and crop product, from
world_hours_result.json, shared out over the uses of that crop's kilocalories,
from the FAO food balance sheets (fbs_2022.csv). Three conventions; see
DECLARED.md. Standard library only; run with python -I.

Run:  python -I food_hours_by_line.py
      python -I food_hours_by_line.py --test      # H1 to H4
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from food_balance import RAW, GROUP_OF, GROUPS, DERIVED_PLANT, PRIMARY_CROPS, EL   # noqa: E402

FBS = os.path.join(os.path.dirname(HERE), "data", "fao", "fbs_2022.csv")
PWT = "--pwt" in sys.argv          # use the hours with paid leave taken out (hours_per_worker.py)
SUF = "_pwt" if PWT else ""
O = json.load(open(os.path.join(HERE, f"world_hours{SUF}_result.json")))
BAND = json.load(open(os.path.join(HERE, f"food_hours_per_kcal{SUF}_result.json")))["by_region"]
OUT = os.path.join(HERE, f"food_hours_by_line{SUF}_result.json")
NEED = 2353

# FAO area code -> region of the table
EXIO = {11: "AT", 255: "BE", 27: "BG", 50: "CY", 167: "CZ", 79: "DE", 54: "DK", 63: "EE", 203: "ES",
        67: "FI", 68: "FR", 84: "GR", 98: "HR", 97: "HU", 104: "IE", 106: "IT", 126: "LT", 256: "LU",
        119: "LV", 134: "MT", 150: "NL", 173: "PL", 174: "PT", 183: "RO", 210: "SE", 198: "SI",
        199: "SK", 229: "GB", 231: "US", 110: "JP", 41: "CN", 33: "CA", 117: "KR", 21: "BR",
        100: "IN", 138: "MX", 185: "RU", 10: "AU", 211: "CH", 223: "TR", 214: "TW", 162: "NO",
        101: "ID", 202: "ZA"}
ROW = {
    "WM": [13, 59, 102, 103, 105, 112, 118, 121, 221, 179, 194, 212, 225, 249],
    "WE": [3, 57, 80, 99, 146, 154, 272, 273, 230],
    "WF": [4, 7, 20, 32, 35, 39, 45, 46, 53, 72, 74, 75, 81, 90, 107, 114, 122, 123, 124, 129, 130,
           133, 136, 137, 143, 144, 147, 158, 159, 175, 181, 184, 193, 195, 197, 209, 215, 217, 222,
           226, 233, 238, 250, 251, 276],
    "WL": [8, 9, 12, 14, 19, 23, 40, 44, 48, 55, 56, 58, 60, 86, 89, 91, 93, 95, 109, 157, 166, 169,
           170, 188, 189, 191, 207, 220, 234, 236],
    "WA": [1, 2, 16, 18, 25, 28, 38, 52, 66, 70, 73, 83, 96, 108, 113, 115, 120, 127, 128, 131, 132,
           141, 145, 148, 149, 153, 155, 156, 165, 168, 171, 176, 208, 213, 216, 219, 227, 235, 237, 244],
}
REGION_OF = dict(EXIO)
for _r, _codes in ROW.items():
    for _c in _codes:
        REGION_OF[_c] = _r

CROPS = ["Paddy rice", "Wheat", "Cereal grains nec", "Vegetables, fruit, nuts", "Oil seeds",
         "Sugar cane, sugar beet", "Crops nec"]


def crop_of(item):
    g = GROUP_OF[item]
    if item == 2807:
        return "Paddy rice"
    if item == 2511:
        return "Wheat"
    return {"Cereals": "Cereal grains nec", "Starchy roots": "Vegetables, fruit, nuts",
            "Pulses": "Vegetables, fruit, nuts", "Treenuts": "Vegetables, fruit, nuts",
            "Vegetables": "Vegetables, fruit, nuts", "Fruits": "Vegetables, fruit, nuts",
            "Oilcrops": "Oil seeds", "Sugar crops": "Sugar cane, sugar beet",
            "Stimulants": "Crops nec", "Spices": "Crops nec"}.get(g)


LINES = ["food for people", "animal feed", "by-products (mostly feed)", "fuel and industry",
         "lost before the shop", "seed", "other (stocks, tourists, residuals)"]
KEYS = ["production", "imports", "exports", "feed", "seed", "losses", "nonfood", "processing",
        "tourist", "residuals", "food_raw", "food_kcal"]


def load():
    cell = {}        # (region, crop) -> element -> kcal
    der = {}         # region -> element -> kcal, processed plant products
    pop = {}
    food_total = {}  # region -> kcal a year, all items
    unmapped = set()
    for row in csv.DictReader(open(FBS, encoding="utf-8")):
        a = int(row["area_code"])
        if a >= 5000 or a == 351:
            continue
        r = REGION_OF.get(a)
        if r is None:
            unmapped.add(row["area"])
            continue
        it, el = int(row["item_code"]), row["element_code"]
        try:
            v = float(row["value"])
        except ValueError:
            continue
        if it == 2501 and el == "511":
            pop[r] = pop.get(r, 0.0) + v * 1000
            continue
        if it not in GROUP_OF or el not in EL:
            continue
        k = EL[el]
        if k == "food_kcal":
            food_total[r] = food_total.get(r, 0.0) + v * 1e6
        g = GROUP_OF[it]
        if g in PRIMARY_CROPS:
            d = cell.setdefault((r, crop_of(it)), {x: 0.0 for x in KEYS})
        elif g in DERIVED_PLANT:
            d = der.setdefault(r, {x: 0.0 for x in KEYS})
        else:
            continue
        raw = RAW[it] * 1e7
        if k == "food_kcal":
            d["food_kcal"] += v * 1e6
        elif k == "food":
            d["food_raw"] += v * raw
        elif k in d:
            d[k] += v * raw
    return cell, der, pop, food_total, unmapped


def use_vector(c, d):
    """kcal on each line for one region and crop product; d is the region's processed-products pool"""
    proc = max(c["processing"], 0.0)
    v = {ln: 0.0 for ln in LINES}
    v["food for people"] = c["food_kcal"]
    v["by-products (mostly feed)"] = max(c["food_raw"] - c["food_kcal"], 0.0)
    v["animal feed"] = max(c["feed"], 0.0)
    v["fuel and industry"] = max(c["nonfood"], 0.0)
    v["lost before the shop"] = max(c["losses"], 0.0)
    v["seed"] = max(c["seed"], 0.0)
    v["other (stocks, tourists, residuals)"] = max(c["tourist"], 0.0) + max(c["residuals"], 0.0)
    if proc > 0:
        if d is None:
            v["by-products (mostly feed)"] += proc
        else:
            uses = {"food for people": d["food_kcal"], "animal feed": max(d["feed"], 0.0),
                    "fuel and industry": max(d["nonfood"], 0.0), "lost before the shop": max(d["losses"], 0.0)}
            tot = sum(uses.values())
            rho = min(1.0, d["production"] / d["_processed_in"]) if d.get("_processed_in", 0) > 0 else 0.0
            if tot <= 0:
                rho = 0.0
            for ln, u in uses.items():
                v[ln] += proc * rho * (u / tot if tot > 0 else 0.0)
            v["by-products (mostly feed)"] += proc * (1.0 - rho)
    return v


def shares(v):
    t = sum(v.values())
    return {k: (x / t if t > 0 else 0.0) for k, x in v.items()}, t


def run():
    cell, der, pop, food_total, unmapped = load()
    regions = list(O["worked_by_region"].keys())
    pidx = {p: i for i, p in enumerate(O["products"])}
    for r in der:
        der[r]["_processed_in"] = sum(max(cell[(r, c)]["processing"], 0.0) for c in CROPS if (r, c) in cell)
    vec = {k: use_vector(c, der.get(k[0])) for k, c in cell.items()}
    # world and importers' shares by crop
    world_sh, imp_sh = {}, {}
    for c in CROPS:
        wv = {ln: 0.0 for ln in LINES}
        iv = {ln: 0.0 for ln in LINES}
        for r in regions:
            if (r, c) not in cell:
                continue
            s, t = shares(vec[(r, c)])
            for ln in LINES:
                wv[ln] += vec[(r, c)][ln]
            ni = cell[(r, c)]["imports"] - cell[(r, c)]["exports"]
            if ni > 0:
                for ln in LINES:
                    iv[ln] += ni * s[ln]
        world_sh[c] = shares(wv)[0]
        imp_sh[c] = shares(iv)[0] if sum(iv.values()) > 0 else world_sh[c]
    hours = {ln: 0.0 for ln in LINES}
    kcal = {ln: 0.0 for ln in LINES}
    by_region = {}
    by_crop = {c: {ln: 0.0 for ln in LINES} for c in CROPS}
    total_h = 0.0
    for r in regions:
        by_region[r] = {ln: 0.0 for ln in LINES}
        for c in CROPS:
            h = O["chain_by_region"][r][pidx[c]] * 1e6
            total_h += h
            if (r, c) in cell and sum(vec[(r, c)].values()) > 0:
                s, _ = shares(vec[(r, c)])
                prod = cell[(r, c)]["production"]
                ne = max(cell[(r, c)]["exports"] - cell[(r, c)]["imports"], 0.0)
                x = min(1.0, ne / prod) if prod > 0 else 0.0
            else:
                s, x = world_sh[c], 0.0
            for ln in LINES:
                part = h * ((1 - x) * s[ln] + x * imp_sh[c][ln])
                hours[ln] += part
                by_region[r][ln] += part
                by_crop[c][ln] += part
        for c in CROPS:
            if (r, c) in vec:
                for ln in LINES:
                    kcal[ln] += vec[(r, c)][ln]
    # animals and fishing: hours worked there
    animal_h = sum(O["worked"][i] for i in range(8, 14)) * 1e6
    fish_h = O["worked"][18] * 1e6
    fibre_h = sum(O["chain_by_region"][r][pidx["Plant-based fibers"]] for r in regions) * 1e6
    # food above the need, by buying region
    food_products = list(range(0, 6)) + list(range(7, 14)) + [18] + list(range(42, 53))
    goods = list(range(0, 149))
    trade = [153, 154]
    above = {}
    tot_food_h = tot_above_h = tot_rest_h = tot_rest_above = 0.0
    for r in regions:
        b = O["bought_by_buyer_region"][r]
        e = O["final_demand_eur_by_buyer_region"][r]
        ge = sum(e[i] for i in goods)
        share = sum(e[i] for i in food_products) / ge if ge > 0 else 0.0
        fh = (sum(b[i] for i in food_products) + sum(b[i] for i in trade) * share) * 1e6
        rh = b[155] * 1e6
        sup = food_total.get(r, 0.0) / pop[r] / 365 if pop.get(r) else 0.0
        a = max(0.0, 1 - NEED / sup) if sup > 0 else 0.0
        above[r] = dict(supply=sup, share_above=a, food_hours=fh, hours_above=fh * a,
                        restaurant_hours=rh, population=pop.get(r, 0.0))
        tot_food_h += fh
        tot_above_h += fh * a
        tot_rest_h += rh
        tot_rest_above += rh * a
    # H2: mapping check
    fbs_k = {r: sum(cell[(r, c)]["production"] for c in CROPS[:6] if (r, c) in cell) for r in regions}
    big = sorted(regions, key=lambda r: -BAND[r]["kcal"][1])[:6]
    h2 = {r: dict(fbs=fbs_k[r], low=BAND[r]["kcal"][0], high=BAND[r]["kcal"][2],
                  ok=0.9 * BAND[r]["kcal"][0] <= fbs_k[r] <= 1.1 * BAND[r]["kcal"][2]) for r in big}
    out = dict(lines=LINES, hours=hours, kcal=kcal, total_crop_hours=total_h, by_region=by_region,
               by_crop=by_crop, animal_farm_hours=animal_h, fishing_hours=fish_h, fibre_hours=fibre_h,
               above=above, food_hours_bought=tot_food_h, hours_above_need=tot_above_h,
               restaurant_hours=tot_rest_h, restaurant_hours_above=tot_rest_above,
               h2=h2, unmapped=sorted(unmapped), world_pop=sum(pop.values()))
    json.dump(out, open(OUT, "w"), indent=1)
    return out


NAMES = {"IN": "India", "CN": "China", "US": "United States", "ID": "Indonesia", "BR": "Brazil",
         "WF": "Rest of Africa", "WA": "Rest of Asia and Pacific", "WL": "Rest of America",
         "WM": "Rest of Middle East", "WE": "Rest of Europe", "RU": "Russia", "DE": "Germany",
         "FR": "France", "JP": "Japan", "MX": "Mexico", "TR": "Turkey"}


def show(o):
    T = o["total_crop_hours"]
    K = sum(o["kcal"].values())
    print(f"crop hours with suppliers, seven crop products: {T / 1e9:.1f} billion; FAO areas not mapped: {o['unmapped']}")
    print(f"\n{'line':<40}{'bn hours':>10}{'% hours':>9}{'% kcal':>8}{'h a person':>12}")
    for ln in o["lines"]:
        print(f"{ln:<40}{o['hours'][ln] / 1e9:10.1f}{100 * o['hours'][ln] / T:9.1f}{100 * o['kcal'][ln] / K:8.1f}"
              f"{o['hours'][ln] / o['world_pop']:12.1f}")
    print(f"\nanimal farm hours {o['animal_farm_hours'] / 1e9:.1f} bn; fishing {o['fishing_hours'] / 1e9:.1f} bn; "
          f"fibre crops (not food) {o['fibre_hours'] / 1e9:.1f} bn")
    print("\nBY CROP PRODUCT, billion hours")
    print(f"{'':<26}" + "".join(f"{ln[:11]:>12}" for ln in o["lines"]))
    for c, v in o["by_crop"].items():
        print(f"{c:<26}" + "".join(f"{v[ln] / 1e9:12.1f}" for ln in o["lines"]))
    print("\nBY REGION, billion hours (largest first)")
    rows = sorted(o["by_region"].items(), key=lambda kv: -sum(kv[1].values()))[:12]
    for r, v in rows:
        print(f"{NAMES.get(r, r):<26}" + "".join(f"{v[ln] / 1e9:12.1f}" for ln in o["lines"]))
    print(f"\nFOOD ABOVE THE NEED OF {NEED}, by buying region")
    print(f"{'region':<26}{'supply':>8}{'% above':>9}{'food bn h':>11}{'bn h above':>12}")
    for r, v in sorted(o["above"].items(), key=lambda kv: -kv[1]["food_hours"])[:14]:
        print(f"{NAMES.get(r, r):<26}{v['supply']:8.0f}{100 * v['share_above']:9.1f}{v['food_hours'] / 1e9:11.1f}{v['hours_above'] / 1e9:12.1f}")
    print(f"world: food hours bought {o['food_hours_bought'] / 1e9:.1f} bn; above the need {o['hours_above_need'] / 1e9:.1f} bn "
          f"= {100 * o['hours_above_need'] / o['food_hours_bought']:.1f}%; "
          f"hotels and restaurants {o['restaurant_hours'] / 1e9:.1f} bn, above {o['restaurant_hours_above'] / 1e9:.1f} bn")
    print("\nH2 mapping check:", {r: (f"{v['fbs']:.2e}", f"{v['low']:.2e}-{v['high']:.2e}", v["ok"]) for r, v in o["h2"].items()})


def test(o):
    bad = 0

    def chk(name, ok, msg):
        nonlocal bad
        print(("pass " if ok else "FAIL ") + name + ": " + msg)
        bad += (not ok)
    T = o["total_crop_hours"]
    s = sum(o["hours"].values())
    chk("H1", abs(s - T) / T <= 0.001, f"{s / 1e9:.1f} against {T / 1e9:.1f}")
    fails = [r for r, v in o["h2"].items() if not v["ok"]]
    chk("H2", len(fails) <= 1, f"outside the band: {fails}")
    f = o["hours"]["food for people"] / T
    chk("H3", 0.50 <= f <= 0.80, f"{100 * f:.1f}%")
    a = o["hours_above_need"] / o["food_hours_bought"]
    chk("H4", 0.05 <= a <= 0.216, f"{100 * a:.1f}%")
    return bad


if __name__ == "__main__":
    o = run()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o) else 0)
    show(o)
