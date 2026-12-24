#!/usr/bin/env python3
"""
need_by_group.py -- the EAT-Lancet reference diet (2019, Willett and others, Table 1, grams a
person a day) set against FAO 2022 food supply at the shop, by food group, for the world and the
regions of food_groups.py. Grams, kilocalories, and hours (farm and chain hours with paid leave
taken out, the rates of food_groups.py).

Declared before the run in DECLARED.md (2026-12-23). Standard library only; run with python -I,
because the FAO input is a downloaded file. Reads 06-simulation/data/ and writes only this folder.

Run:  python -I need_by_group.py            # tables; writes need_by_group_result.json
      python -I need_by_group.py --test     # self-tests S1 to S7
No random numbers are used, so there is no seed.
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
NEIGHBOUR = os.path.join(SIM, "essentials-by-category")
sys.path.insert(0, NEIGHBOUR)
import food_groups as fg                 # noqa: E402  (its loaders and hours rates)
from food_balance import GROUPS          # noqa: E402
from food_hours_by_line import REGION_OF  # noqa: E402

OUT = os.path.join(HERE, "need_by_group_result.json")
FBS = fg.FBS

# Need, grams a person a day: Willett and others 2019, Table 1, as given in the request.
NEED = {"Whole grains": 232, "Starchy vegetables": 50, "Vegetables": 300, "Fruit": 200, "Dairy": 250,
        "Red meat": 14, "Poultry": 29, "Eggs": 13, "Fish": 28, "Legumes": 75, "Nuts": 50,
        "Added fats": 52, "Added sugar": 31}
NEED_TOTAL = 1324          # by hand: sum of the thirteen figures

R = lambda a, b: set(range(a, b + 1))
ITEMS = {   # need group -> FAO food-balance item codes
    "Whole grains": GROUPS["Cereals"], "Starchy vegetables": GROUPS["Starchy roots"],
    "Vegetables": GROUPS["Vegetables"], "Fruit": GROUPS["Fruits"], "Dairy": {2848},
    "Red meat": {2731, 2732, 2733}, "Poultry": {2734}, "Eggs": {2744}, "Fish": GROUPS["Fish and seafood"],
    "Legumes": GROUPS["Pulses"], "Nuts": {2551, 2552},      # tree nuts and groundnuts (2552)
    "Added fats": GROUPS["Vegetable oils"] | GROUPS["Animal fats"], "Added sugar": GROUPS["Sugar and sweeteners"],
}
PARENT = {   # need group -> the group of food_groups.BUY whose hours it uses
    "Whole grains": "Cereals", "Starchy vegetables": "Roots to fruit", "Vegetables": "Roots to fruit",
    "Fruit": "Roots to fruit", "Legumes": "Roots to fruit", "Nuts": "Roots to fruit",
    "Dairy": "Milk", "Red meat": "Meat", "Poultry": "Meat", "Eggs": "Eggs, other animal products",
    "Fish": "Fish", "Added fats": "Oil crops and oils", "Added sugar": "Sugar crops and sugar"}
PARENT_FAO = {b[0]: b[3] for b in fg.BUY}     # parent -> FAO groups (for its tonnes)
SETS = {"World": fg.REGIONS, "European Union (27)": fg.EU, "United States": ["US"], "China": ["CN"],
        "India": ["IN"], "Africa outside South Africa": ["WF"], "Brazil": ["BR"]}
CODE_GROUP = {c: g for g in ITEMS for c in ITEMS[g]}


def load_items():
    """item-level food tonnes and kcal per region, for the items above; population per region"""
    t, k, pop = {}, {}, {}
    wanted = set(CODE_GROUP)
    for row in csv.DictReader(open(FBS, encoding="utf-8")):
        a = int(row["area_code"])
        if a >= 5000 or a == 351:
            continue
        r = REGION_OF.get(a)
        if r is None:
            continue
        it, el = int(row["item_code"]), row["element_code"]
        try:
            v = float(row["value"])
        except ValueError:
            continue
        if it == 2501 and el == "511":
            pop[r] = pop.get(r, 0.0) + v * 1000
        elif it in wanted and el == "5142":
            g = CODE_GROUP[it]
            t[(r, g)] = t.get((r, g), 0.0) + v * 1000          # tonnes a year
        elif it in wanted and el == "661":
            g = CODE_GROUP[it]
            k[(r, g)] = k.get((r, g), 0.0) + v * 1e6           # kcal a year
    return t, k, pop


def split_rates(parent_h, parent_k, parent_t_kg, kcal_per_kg):
    """hours for each kg of a group inside a parent product.
    K: the parent's hours follow its kilocalories. T: they follow its kilograms."""
    hk = parent_h / parent_k * kcal_per_kg if parent_k > 0 else float("nan")
    ht = parent_h / parent_t_kg if parent_t_kg > 0 else float("nan")
    return hk, ht


def gap(supply_g, need_g):
    """(surplus, shortfall) in the unit of the inputs; one of the two is zero"""
    d = supply_g - need_g
    return (d, 0.0) if d > 0 else (0.0, -d)


def run():
    d, pop_fg, _ = fg.load_fao()
    t, k, pop = load_items()
    bgs = fg.buyer_groups(d, pop_fg)
    # world kcal for each gram of each group, used to turn the need into kilocalories
    kcal_per_g_world = {}
    for g in NEED:
        T = sum(t.get((r, g), 0.0) for r in fg.REGIONS)
        K = sum(k.get((r, g), 0.0) for r in fg.REGIONS)
        kcal_per_g_world[g] = K / (T * 1e6)
    need_kcal = {g: NEED[g] * kcal_per_g_world[g] for g in NEED}
    res = dict(need_g=NEED, need_kcal=need_kcal, need_kcal_total=sum(need_kcal.values()),
               kcal_per_g_world=kcal_per_g_world, sets={})
    for sname, regs in SETS.items():
        P = sum(pop.get(r, 0.0) for r in regs)
        # parent hours (main convention), kcal, and tonnes at the shop, summed over the regions
        ph, pk, pt = {}, {}, {}
        for r in regs:
            for n, h, kc in fg.variant_groups(bgs[r], "main"):
                ph[n] = ph.get(n, 0.0) + h
                pk[n] = pk.get(n, 0.0) + kc
            for n, _, _, fgs in fg.BUY:
                pt[n] = pt.get(n, 0.0) + sum(d["food_t"].get((r, x), 0.0) for x in fgs)
        rows = {}
        for g, need in NEED.items():
            T = sum(t.get((r, g), 0.0) for r in regs)
            K = sum(k.get((r, g), 0.0) for r in regs)
            sup_g = T * 1e6 / P / 365                       # grams a person a day
            sup_k = K / P / 365
            kpk = K / (T * 1e3) if T else float("nan")      # kcal for each kg
            par = PARENT[g]
            hK, hT = split_rates(ph[par], pk[par], pt[par] * 1e3, kpk)
            sg, fg_ = gap(sup_g, need)
            sk, fk = gap(sup_k, need_kcal[g])
            kg_year = lambda gd: gd * 365 / 1000 * P          # kilograms a year, all people
            rows[g] = dict(supply_g=sup_g, need_g=need, surplus_g=sg, shortfall_g=fg_,
                           supply_kcal=sup_k, need_kcal=need_kcal[g], surplus_kcal=sk, shortfall_kcal=fk,
                           h_per_kg_K=hK, h_per_kg_T=hT,
                           surplus_h_K=kg_year(sg) * hK, surplus_h_T=kg_year(sg) * hT,
                           shortfall_h_K=kg_year(fg_) * hK, shortfall_h_T=kg_year(fg_) * hT,
                           supply_h_K=kg_year(sup_g) * hK, supply_h_T=kg_year(sup_g) * hT)
        res["sets"][sname] = dict(pop=P, rows=rows,
                                  close_h_K=sum(v["shortfall_h_K"] for v in rows.values()),
                                  close_h_T=sum(v["shortfall_h_T"] for v in rows.values()),
                                  surplus_h_K=sum(v["surplus_h_K"] for v in rows.values()),
                                  surplus_h_T=sum(v["surplus_h_T"] for v in rows.values()),
                                  supply_kcal=sum(v["supply_kcal"] for v in rows.values()))
    return res, d, t, k, pop


def show(o):
    print("EAT-Lancet 2019 reference (Willett and others 2019, Table 1) against FAO 2022 food supply at the shop")
    print(f"Need, grams a day, sum {sum(NEED.values())}; kilocalories = grams x the world's FAO kcal for each gram of the group "
          f"-> {o['need_kcal_total']:.0f} kcal a day (the 2019 paper's own total is about 2,500)")
    print("Hours: worked, paid leave taken out (food_groups.py, main convention). K = hours of the roots-to-fruit product "
          "follow kcal; T = they follow kg. Other parents: same two readings.")
    for sname, s in o["sets"].items():
        print(f"\n== {sname}: {s['pop'] / 1e6:,.0f} million people ==")
        print(f"  {'group':<19}{'need g':>7}{'supply g':>9}{'short g':>8}{'surplus g':>10}{'short kcal':>11}{'surpl kcal':>11}"
              f"{'h/kg K':>8}{'h/kg T':>8}{'short Mh K':>11}{'short Mh T':>11}{'surpl Mh K':>11}{'surpl Mh T':>11}")
        for g, v in s["rows"].items():
            print(f"  {g:<19}{v['need_g']:7.0f}{v['supply_g']:9.0f}{v['shortfall_g']:8.0f}{v['surplus_g']:10.0f}"
                  f"{v['shortfall_kcal']:11.0f}{v['surplus_kcal']:11.0f}{v['h_per_kg_K']:8.3f}{v['h_per_kg_T']:8.3f}"
                  f"{v['shortfall_h_K'] / 1e6:11.1f}{v['shortfall_h_T'] / 1e6:11.1f}{v['surplus_h_K'] / 1e6:11.1f}{v['surplus_h_T'] / 1e6:11.1f}")
        print(f"  CLOSE EVERY SHORTFALL: K {s['close_h_K'] / 1e9:.2f} billion h a year ({s['close_h_K'] / s['pop']:.1f} h a person); "
              f"T {s['close_h_T'] / 1e9:.2f} billion h ({s['close_h_T'] / s['pop']:.1f} h a person). Surplus hours: "
              f"K {s['surplus_h_K'] / 1e9:.1f}, T {s['surplus_h_T'] / 1e9:.1f} billion.  (Mh = million hours a year)")
    outcomes(o)


def outcomes(o):
    S = o["sets"]
    res = []
    af = S["Africa outside South Africa"]["rows"]
    res.append(("D1", 50 <= af["Vegetables"]["supply_g"] <= 200 and 100 <= af["Vegetables"]["shortfall_g"] <= 250,
                f"Africa vegetables supply {af['Vegetables']['supply_g']:.0f} g, short {af['Vegetables']['shortfall_g']:.0f} g"))
    w = S["World"]["rows"]
    fv = w["Vegetables"]["supply_g"] + w["Fruit"]["supply_g"]
    res.append(("D2", 550 <= fv <= 750, f"world fruit + vegetables {fv:.0f} g against need 500"))
    res.append(("D3", 2000 <= o["need_kcal_total"] <= 3000, f"need {o['need_kcal_total']:.0f} kcal"))
    ok = True
    msg = []
    for s in ("European Union (27)", "United States"):
        v = S[s]["rows"]["Red meat"]
        ok &= v["supply_g"] >= 3 * 14
        msg.append(f"{s} {v['supply_g']:.0f} g = {v['supply_g'] / 14:.1f}x")
    res.append(("D4", ok, "; ".join(msg)))
    six = ["European Union (27)", "United States", "China", "India", "Africa outside South Africa", "Brazil"]
    low = min(six, key=lambda s: S[s]["rows"]["Vegetables"]["supply_g"])
    res.append(("D5", low == "Africa outside South Africa", f"lowest vegetable supply: {low} {S[low]['rows']['Vegetables']['supply_g']:.0f} g"))
    a = af["Vegetables"]["supply_g"] + af["Fruit"]["supply_g"]
    res.append(("D6", a < 500, f"Africa fruit + vegetables {a:.0f} g"))
    ok = all(2e10 <= S["World"][key] <= 3e11 for key in ("close_h_K", "close_h_T"))
    res.append(("D7", ok, f"world K {S['World']['close_h_K'] / 1e9:.1f}, T {S['World']['close_h_T'] / 1e9:.1f} billion h"))
    bad = [s for s in six if S[s]["rows"]["Whole grains"]["supply_g"] < 232]
    res.append(("D8", bad == ["European Union (27)"] or (bad and "European Union (27)" in bad and len(bad) == 1) or False,
                f"regions with cereals below 232 g: {bad or 'none'}"))
    big = [(s, S[s]["close_h_K"] / S[s]["close_h_T"]) for s in six if S[s]["close_h_T"] > 0 and S[s]["close_h_K"] > 0]
    wide = [(s, r) for s, r in big if max(r, 1 / r) > 2]
    res.append(("D9", bool(wide), "K/T ratios: " + ", ".join(f"{s} {r:.2f}" for s, r in big)))
    print("\nDECLARED OUTCOMES (DECLARED.md, 2026-12-23)")
    for n, ok, m in res:
        print(f"  {n}: {'HELD' if ok else 'FAILED'}: {m}")
    return res


def test(o, d, t, k, pop):
    bad = 0

    def chk(name, ok, msg):
        nonlocal bad
        print(("pass " if ok else "FAIL ") + name + ": " + msg)
        bad += (not ok)
    chk("S1", sum(NEED.values()) == NEED_TOTAL == 1324 and len(NEED) == 13, f"need sums to {sum(NEED.values())} g (1,324 by hand), 13 groups")
    w = o["sets"]["World"]["rows"]
    fv = w["Vegetables"]["supply_g"] + w["Fruit"]["supply_g"]
    ref = 643.0     # fruit_veg_supply.py EARLIER: world fruit + vegetables, element 645
    chk("S2", abs(fv - ref) / ref <= 0.02, f"world fruit + vegetables {fv:.0f} g against {ref:.0f} g from element 645 of the bulk file")
    P = o["sets"]["World"]["pop"]
    chk("S3", 7.5e9 <= P <= 8.2e9, f"world population {P / 1e9:.2f} billion")
    cer = sum(d["food_k"].get((r, "Cereals"), 0.0) for r in fg.REGIONS)
    mine = sum(k.get((r, "Whole grains"), 0.0) for r in fg.REGIONS)
    chk("S4", abs(cer - mine) / cer <= 1e-6, f"cereal kcal, this loader {mine:.4g} against food_groups.py {cer:.4g}")
    hk, ht = split_rates(100.0, 1000.0, 10.0, 50.0)
    chk("S5", abs(hk - 5.0) < 1e-9 and abs(ht - 10.0) < 1e-9, f"made-up parent 100 h, 1000 kcal, 10 kg: K {hk} (5 by hand), T {ht} (10 by hand)")
    a_h = 8 * split_rates(100.0, 1000.0, 11.0, 50.0)[0]       # 8 kg at 50 kcal/kg = 400 kcal
    b_h = 3 * split_rates(100.0, 1000.0, 11.0, 200.0)[0]      # 3 kg at 200 kcal/kg = 600 kcal
    chk("S6", abs(a_h + b_h - 100.0) < 1e-9, f"K hours of two groups that split the parent's kcal add back to {a_h + b_h} (100 by hand)")
    s1, f1 = gap(100, 300)
    s2, f2 = gap(400, 300)
    chk("S7", (s1, f1, s2, f2) == (0.0, 200, 100, 0.0), f"gap(100,300)=({s1},{f1}), gap(400,300)=({s2},{f2}) (0,200,100,0 by hand)")
    # a check that can fail on the data: each group's rates must be positive wherever the group has supply
    neg = [(s, g) for s, v in o["sets"].items() for g, r in v["rows"].items()
           if r["supply_g"] > 0 and not (r["h_per_kg_K"] >= 0 and r["h_per_kg_T"] >= 0)]
    chk("S8", not neg, f"every hours-per-kg rate is a number at or above zero ({len(neg)} breaks)")
    return bad


if __name__ == "__main__":
    o, d, t, k, pop = run()
    if "--test" in sys.argv:
        raise SystemExit(1 if test(o, d, t, k, pop) else 0)
    show(o)
    json.dump(o, open(OUT, "w"), indent=1, default=str)
