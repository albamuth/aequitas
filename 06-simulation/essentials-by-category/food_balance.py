#!/usr/bin/env python3
"""
food_balance.py -- where the food goes, in kilocalories, 2022.

Source: FAOSTAT Food Balances, the 2022 rows (fbs_2022.csv, cut from the bulk
file by the command in RESULTS.md). Standard library only; run with python -I,
because the input is a downloaded file.

Kilocalories:
  food            the FAO's own food kilocalories for the item.
  every other use of a plant item (produced, traded, fed, sown, lost, processed,
  non-food): tonnes times the energy of the raw item, from the FAO Food Balance
  Sheets handbook, annex I (RAW below).
  animal items    the item's food kilocalories divided by its food tonnes in
                  the same country; the world figure where the country eats none.

The first version used the animal rule for plants too. It failed check B6: it
gave whole maize the energy of maize flour (2,706 kcal a kg in the US, against
3,560 for the grain). FOOD_BALANCE_RUN_first_rule.txt keeps that output.

Run:  python -I food_balance.py [path to fbs_2022.csv]
      python -I food_balance.py --test
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = os.path.join(os.path.dirname(HERE), "data", "fao", "fbs_2022.csv")
OUT = os.path.join(HERE, "food_balance_result.json")
NEED = 2353

EL = {"5511": "production", "5611": "imports", "5911": "exports", "5072": "stock",
      "5301": "supply", "5521": "feed", "5527": "seed", "5123": "losses",
      "5131": "processing", "5154": "nonfood", "5171": "tourist", "5170": "residuals",
      "5142": "food", "661": "food_kcal"}
USES = ["food", "feed", "seed", "losses", "nonfood", "tourist", "residuals"]

R = lambda a, b: set(range(a, b + 1))
GROUPS = {   # leaf item codes
    "Cereals": R(2511, 2520) | {2807},
    "Starchy roots": R(2531, 2535),
    "Sugar crops": {2536, 2537},
    "Pulses": R(2546, 2549),
    "Treenuts": {2551},
    "Oilcrops": R(2552, 2570),
    "Vegetables": R(2601, 2605),
    "Fruits": R(2611, 2625),
    "Stimulants": R(2630, 2635),
    "Spices": R(2640, 2645),
    "Sugar and sweeteners": R(2541, 2543) | {2745},
    "Vegetable oils": R(2571, 2586),
    "Alcoholic beverages": R(2655, 2659),
    "Meat": R(2731, 2735),
    "Offals": {2736},
    "Animal fats": {2737, 2740, 2743, 2781, 2782},
    "Milk": {2848},
    "Eggs": {2744},
    "Fish and seafood": R(2761, 2769),
    "Aquatic plants": {2775},
    "Miscellaneous": {2680, 2899},
}
PRIMARY_CROPS = ["Cereals", "Starchy roots", "Sugar crops", "Pulses", "Treenuts", "Oilcrops",
                 "Vegetables", "Fruits", "Stimulants", "Spices"]
DERIVED_PLANT = ["Sugar and sweeteners", "Vegetable oils", "Alcoholic beverages"]
ANIMAL = ["Meat", "Offals", "Animal fats", "Milk", "Eggs", "Fish and seafood"]
PLANT = PRIMARY_CROPS + DERIVED_PLANT
GROUP_OF = {c: g for g, cs in GROUPS.items() for c in cs}
AREAS = {"5000": "World", "231": "United States of America", "41": "China, mainland",
         "100": "India", "21": "Brazil", "101": "Indonesia", "79": "Germany", "68": "France",
         "185": "Russian Federation", "159": "Nigeria"}


# kcal in 100 g of the raw item, FAO Food Balance Sheets handbook, annex I.
RAW = {
    2511: 334, 2807: 280, 2513: 332, 2514: 356, 2515: 319, 2516: 385, 2517: 340, 2518: 343, 2520: 340,
    2531: 67, 2532: 109, 2533: 92, 2534: 91, 2535: 101,
    2536: 30, 2537: 70, 2541: 351, 2542: 373, 2543: 310, 2745: 298,
    2546: 341, 2547: 346, 2549: 340, 2551: 262,
    2552: 414, 2555: 335, 2557: 308, 2558: 494, 2559: 253, 2560: 184, 2561: 573,
    2562: 158,      # the file's "Palm kernels" row holds oil palm fruit (409 million tonnes)
    2563: 175, 2570: 387,
    2601: 17, 2602: 31, 2605: 22,
    2611: 34, 2612: 15, 2613: 16, 2614: 26, 2615: 60, 2616: 75, 2617: 48, 2618: 26, 2619: 156,
    2620: 53, 2625: 45,
    2630: 47, 2633: 414, 2635: 40, 2640: 276, 2641: 318, 2642: 323, 2645: 337,
    2655: 68, 2656: 49, 2657: 47, 2658: 295,
    2659: 0,        # alcohol for non-food use: no row in the annex; left out
}
for _c in range(2571, 2587):
    RAW[_c] = 884   # every vegetable oil


def load(path):
    data = {}     # area -> item -> element -> value
    pop = {}
    total_kcal_day = {}
    for row in csv.DictReader(open(path, encoding="utf-8")):
        a, it, el = row["area_code"], int(row["item_code"]), row["element_code"]
        if a not in AREAS:
            continue
        try:
            v = float(row["value"])
        except ValueError:
            continue
        if it == 2501 and el == "511":
            pop[a] = v * 1000
        elif it == 2901 and el == "664":
            total_kcal_day[a] = v
        elif it in GROUP_OF and el in EL:
            data.setdefault(a, {}).setdefault(it, {})[EL[el]] = v
    return data, pop, total_kcal_day


def factors(items):
    """million kcal per 1000 t, by item, from the item's own food rows"""
    f = {}
    for it, e in items.items():
        if e.get("food", 0) > 0 and e.get("food_kcal", 0) > 0:
            f[it] = e["food_kcal"] / e["food"]
    return f


def balance(a, data, pop, wf):
    items = data[a]
    f = factors(items)
    res = {g: {k: 0.0 for k in ["production", "imports", "exports", "stock", "supply", "processing"] + USES}
           for g in GROUPS}
    nofactor_t = 0.0
    milling = 0.0
    for it, e in items.items():
        g = GROUP_OF[it]
        if g in PLANT:
            raw = RAW[it] * 1e7                    # kcal in 1000 t
            for k in res[g]:
                if k == "food":
                    res[g][k] += e.get("food_kcal", 0.0) * 1e6
                else:
                    res[g][k] += e.get(k, 0.0) * raw
            milling += e.get("food", 0.0) * raw - e.get("food_kcal", 0.0) * 1e6
            continue
        fac = f.get(it, wf.get(it))
        for k in res[g]:
            v = e.get(k, 0.0)
            if fac is None:
                if k == "production":
                    nofactor_t += v
                continue
            res[g][k] += v * fac * 1e6            # kcal
    day = pop[a] * 365
    tot = lambda groups, k: sum(res[g][k] for g in groups)
    out = dict(population=pop[a], per_day={}, groups={g: {k: v / day for k, v in r.items()} for g, r in res.items()},
               production_tonnes_without_factor=nofactor_t)
    pd = out["per_day"]
    pd["crops produced"] = tot(PRIMARY_CROPS, "production") / day
    pd["crops: net exports"] = (tot(PLANT, "exports") - tot(PLANT, "imports")) / day
    pd["crops: added to stocks"] = tot(PLANT, "stock") / day
    for k in USES:
        pd["plant: " + k] = tot(PLANT, k) / day
    pd["plant: by-products of processing and conversion loss"] = (
        tot(PLANT, "processing") - tot(DERIVED_PLANT, "production") + milling) / day
    pd["plant: balance gap"] = (pd["crops produced"] - pd["crops: net exports"] - pd["crops: added to stocks"]
                                - sum(pd["plant: " + k] for k in USES)
                                - pd["plant: by-products of processing and conversion loss"])
    pd["animal products produced"] = tot(ANIMAL, "production") / day
    pd["animal: food"] = tot(ANIMAL, "food") / day
    pd["animal: net exports"] = (tot(ANIMAL, "exports") - tot(ANIMAL, "imports")) / day
    pd["animal: other uses, losses, processing"] = (
        tot(ANIMAL, "feed") + tot(ANIMAL, "seed") + tot(ANIMAL, "losses") + tot(ANIMAL, "nonfood")
        + tot(ANIMAL, "tourist") + tot(ANIMAL, "residuals") + tot(ANIMAL, "processing")) / day
    pd["food supply, all items (this run's sum)"] = sum(res[g]["food"] for g in GROUPS) / day
    return out


def run(path):
    data, pop, total = load(path)
    wf = factors(data["5000"])
    out = {"need": NEED, "areas": {}}
    for a, name in AREAS.items():
        b = balance(a, data, pop, wf)
        b["fao_food_supply_kcal_day"] = total.get(a)
        out["areas"][name] = b
    # identity B2 on world tonnes
    dev = 0.0
    sup = 0.0
    for it, e in data["5000"].items():
        uses = sum(e.get(k, 0.0) for k in USES) + e.get("processing", 0.0)
        dev += abs(uses - e.get("supply", 0.0))
        sup += abs(e.get("supply", 0.0))
    out["world_use_minus_supply_share"] = dev / sup
    json.dump(out, open(OUT, "w"), indent=1)
    return out


def show(out):
    for name, b in out["areas"].items():
        pd = b["per_day"]
        print(f"\n{name}: {b['population'] / 1e6:,.1f} million people. Kilocalories a person a day.")
        print(f"  FAO food supply, grand total: {b['fao_food_supply_kcal_day']:.0f}   need: {NEED}")
        for k, v in pd.items():
            print(f"  {k:<58}{v:9.0f}")
        cp = pd["crops produced"]
        print(f"  crops produced / need: {cp / NEED:.2f}")
        ends = sum(pd["plant: " + k] for k in USES) + pd["plant: by-products of processing and conversion loss"]
        print(f"  plant end uses, sum {ends:.0f}; shares: " + ", ".join(
            f"{k} {100 * pd['plant: ' + k] / ends:.1f}%" for k in USES)
            + f", by-products {100 * pd['plant: by-products of processing and conversion loss'] / ends:.1f}%")


def test(out):
    bad = 0
    w = out["areas"]["World"]
    u = out["areas"]["United States of America"]
    pd = w["per_day"]

    def chk(name, ok, msg):
        nonlocal bad
        print(("pass " if ok else "FAIL ") + name + ": " + msg)
        bad += (not ok)
    t = w["fao_food_supply_kcal_day"]
    chk("B1", 2925 <= t <= 3045, f"{t:.0f}")
    chk("B2", out["world_use_minus_supply_share"] <= 0.01, f"{100 * out['world_use_minus_supply_share']:.2f}%")
    s = pd["food supply, all items (this run's sum)"]
    chk("B3", abs(s - t) / t <= 0.005, f"sum {s:.0f}, FAO {t:.0f}")
    cp = pd["crops produced"] * w["population"] * 365
    chk("B4", 1.33e16 <= cp <= 2.27e16, f"{cp:.3e}")
    ends = sum(pd["plant: " + k] for k in USES) + pd["plant: by-products of processing and conversion loss"]
    fs = pd["plant: feed"] / ends
    chk("B5", 0.20 <= fs <= 0.45, f"{100 * fs:.1f}%")
    ucp = u["per_day"]["crops produced"]
    chk("B6", 14200 <= ucp <= 21700, f"{ucp:.0f}")
    gap = abs(pd["plant: balance gap"]) / pd["crops produced"]
    chk("B7", gap <= 0.01, f"world plant balance gap {100 * gap:.2f}% of crops produced")
    return bad


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    o = run(args[0] if args else DEFAULT)
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o) else 0)
    show(o)
