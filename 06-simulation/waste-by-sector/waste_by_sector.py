#!/usr/bin/env python3
"""
waste_by_sector.py -- take the waste of each sector out of the 1,380-hour
anchor, and measure the band's upper edge rho* again.

Request sr-20261120-waste-by-sector-and-the-plausible-range-of-r
(author's ruling of 2026-11-19). The choices and the outcomes were declared
in DECLARED.md before this file was run.

THE MODEL
  A waste share w of the hours means the same life takes 1,380 x (1 - w) hours.
  The physical envelope is unchanged, so it makes 1 / (1 - w) times the units:
      hours a unit    13.80 x (1 - w)
      capacity share  0.85 / (1 - w)          (0.85 is ASSUMED, not measured)
  The edge rho* is found by stable-band's own functions, exactly as
  stable_band_capshare.py finds it for a peer method with ratio = 1 - w.
  Class C "consumption above a typical life" is different: it cuts wants from
  the top (a cap on wants), and leaves hours a unit alone.

INPUTS
  02-research/Data_sector-waste.md  the rows, typed below and tested against it
  sector_hours_result.json          hours by sector, from sector_hours.py

Run:  python waste_by_sector.py            # the run (about 15 minutes)
      python waste_by_sector.py --test     # self-tests, each can fail
      python waste_by_sector.py --arith    # the hours table only (seconds)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
ROOT = os.path.dirname(SIM)
sys.path.insert(0, os.path.join(SIM, "stable-band"))
import stable_band as sb                      # noqa: E402
import stable_band_cumulative as sc           # noqa: E402
import stable_band_methods as sm              # noqa: E402
import stable_band_payers as sp               # noqa: E402

NOTE = os.path.join(ROOT, "02-research", "Data_sector-waste.md")
SECTORS = os.path.join(HERE, "sector_hours_result.json")
OUT = os.path.join(HERE, "waste_by_sector_result.json")

ANCHOR = 1380.0
CAP = 0.85                       # ASSUMED share of wants the US method makes
FLOORS = (2.0, 6.0, 10.0, 14.0)
PUBLISHED = {2.0: 1.017, 6.0: 0.485, 10.0: 0.330, 14.0: 0.253}
HOUSING_BUILD = (31.0, 61.0)     # Track 2, h a year, low and high
WORLD_HAVE, WORLD_NEED_US = 6.5, 10.4          # trillion hours a year
ENERGY = 0.19
D_NOW, D_ALL = (0.61, 0.67), (0.66, 0.73)      # US hours a head / 1,380
ADD_BACK_H = 1.0                 # a network's own work, Foundations 4.7, illustrative

# ---- the rows of Data_sector-waste.md 0.2, low and high, as fractions ----
ROWS = {
    "food":            ("Food", 0.14, 0.29),
    "goods":           ("Goods that fail or date early", 0.02, 0.21),
    "clothing_unused": ("Clothing destroyed before use", 0.04, 0.09),
    "housing":         ("Housing that is empty and usable", 0.008, 0.015),
    "health":          ("Health care that did no good", 0.02, 0.09),
    "money":           ("Lending, insurance, property dealing", 0.053, 0.124),
    "armed":           ("Armed forces and the work that supplies them", 0.015, 0.029),
    "top":             ("Consumption of the top two fifths", 0.168, 0.277),
}
HEALTH_H = (4.0, 19.0)           # the health row, in hours of the 1,380
# the goods note's three shares, low and high (Data_waste-product-lifetimes.md)
GOODS_SHARES = {"Vehicles": (0.0, 0.133),
                "Furnishings and equipment": (0.078, 0.35),
                "Clothing and footwear": (0.0, 0.25)}


# =============================================================================
# arithmetic
# =============================================================================

def sectors():
    o = json.load(open(SECTORS))
    k = ANCHOR / o["total"]                    # per person -> the 1,380 basis
    return o, k


def class_a_hours(o, k, case, food_wide=None):
    """Hours of the 1,380 that class A takes. case 0 = low, 1 = high.
    food_wide: None -> the declared rule (low: food at home; high: also hotels
    and restaurants). True / False force one base, for the corner table."""
    b = {n: v * k for n, v in o["bought"].items()}
    wide = (case == 1) if food_wide is None else food_wide
    food_base = b["Food eaten at home"] + (b["Hotels and restaurants"] if wide else 0.0)
    food = ROWS["food"][1 + case] * food_base
    cl = b["Clothing and footwear"]
    cl_left = (1 - GOODS_SHARES["Clothing and footwear"][case]) * (1 - ROWS["clothing_unused"][1 + case])
    clothing = cl * (1 - cl_left)
    vehicles = GOODS_SHARES["Vehicles"][case] * b["Vehicles"]
    furnish = GOODS_SHARES["Furnishings and equipment"][case] * b["Furnishings and equipment"]
    housing = ROWS["housing"][1 + case] * (b["Shelter services"] + HOUSING_BUILD[case])
    health = HEALTH_H[case]
    parts = dict(food=food, clothing=clothing, vehicles=vehicles, furnishings=furnish,
                 housing=housing, health=health)
    return parts, sum(parts.values())


def class_b_hours(o, k, case, domestic=False):
    base = o["worked_in_us_total"] * k if domestic else ANCHOR
    return ROWS["money"][1 + case] * base - ADD_BACK_H


def combine(*shares):
    left = 1.0
    for s in shares:
        left *= (1.0 - s)
    return 1.0 - left


def basket_after(o, case, b_share):
    """The two essentials baskets with the waste of their own sectors out.
    Per person, EXIOBASE basis, as essentials-basket/RESULTS.md prints them."""
    bo = o["bought"]
    food = ROWS["food"][1 + case] * bo["Food eaten at home"]
    cl_left = (1 - GOODS_SHARES["Clothing and footwear"][case]) * (1 - ROWS["clothing_unused"][1 + case])
    clothing = bo["Clothing and footwear"] * (1 - cl_left)
    housing = ROWS["housing"][1 + case] * (bo["Shelter services"] + HOUSING_BUILD[case])
    health = HEALTH_H[case]
    furn125 = 78.1 * GOODS_SHARES["Furnishings and equipment"][case]   # 'Furniture and other goods', broad only
    narrow_cut = food + clothing + housing + health
    broad_cut = narrow_cut + furn125
    nar = tuple((e - narrow_cut) * (1 - b_share) for e in sm.NARROW)
    bro = tuple((e - broad_cut) * (1 - b_share) for e in sm.BROAD)
    return nar, bro


def cap_for_share(x, share):
    """The cap on wants that removes `share` of all wants, cut from the top."""
    if share <= 0:
        return np.inf
    xs = np.sort(x)
    tot = xs.sum()
    lo, hi = xs[0], xs[-1]
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        removed = np.maximum(xs - mid, 0.0).sum() / tot
        if removed > share:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def cases(o, k):
    """Every case of the run: name -> dict(w, top, parts)."""
    out = {"US control, no waste out": dict(w=0.0, top=0.0, a=0.0, b=0.0, c=0.0)}
    for case, tag in ((0, "low"), (1, "high")):
        _, ah = class_a_hours(o, k, case)
        a = ah / ANCHOR
        b = class_b_hours(o, k, case) / ANCHOR
        bd = class_b_hours(o, k, case, domestic=True) / ANCHOR
        c = ROWS["armed"][1 + case]
        top = ROWS["top"][1 + case]
        out[f"A, {tag}"] = dict(w=a, top=0.0, a=a, b=0.0, c=0.0)
        out[f"A and B, {tag}"] = dict(w=combine(a, b), top=0.0, a=a, b=b, c=0.0)
        out[f"A, B and C, {tag}"] = dict(w=combine(a, b, c), top=top, a=a, b=b, c=c)
        out[f"A and B, {tag}, B on US hours only"] = dict(w=combine(a, bd), top=0.0, a=a, b=bd, c=0.0)
    return out


def edges_for(w, x, ages, wshare, top, F):
    ratio = 1.0 - wshare
    h = sp.h_of(ratio)
    kap = sm.kappa_of(h)
    R = CAP * x.sum() / ratio                      # capacity, real units (wants uncapped)
    xx = np.minimum(x, cap_for_share(x, top)) if top > 0 else x
    od, fo = sc.edge_one_day(w, xx, F, kap, R)
    cum = [sc.edge_cumulative(w, xx, ages[s], F, kap, R, past_rate=kap * 365.0) for s in sc.AGE_SEEDS]
    cv = np.array([c[0] for c in cum])
    cf = sorted({c[1] for c in cum})
    return dict(h=h, capshare=R / xx.sum(), one_day=od, one_day_flag=fo,
                cum_mean=float(cv.mean()), cum_sd=float(cv.std()), cum_flags=cf)


# =============================================================================
# self-tests -- each can fail
# =============================================================================

def test_typed_rows_equal_the_note():
    text = open(NOTE, encoding="utf-8").read()
    pct = lambda v: (f"{100 * v:.1f}".rstrip("0").rstrip(".")) + "%"
    for key, (start, lo, hi) in ROWS.items():
        line = next((ln for ln in text.splitlines()
                     if ln.startswith("|") and start in ln and "after a network" not in ln), None)
        assert line, f"row not found in the note: {start}"
        cells = [c.strip() for c in line.strip("|").split("|")]
        assert cells[2] == pct(lo) and cells[3] == pct(hi), (key, cells[2], cells[3], pct(lo), pct(hi))
    assert "4 to 19 hours" in text
    print("[ok] the 8 typed rows and the health hours equal Data_sector-waste.md")


def test_control_reproduces_published_edges():
    """L1. Tolerance 0.005, as declared."""
    w, x = sb.build_people()
    R = CAP * x.sum()
    for F, pub in PUBLISHED.items():
        e, fl = sc.edge_one_day(w, x, F, sm.kappa_of(ANCHOR), R)
        assert fl == "" and abs(e - pub) <= 0.005, (F, e, pub)
    print("[ok] L1: no waste out reproduces 1.017 / 0.485 / 0.330 / 0.253 within 0.005")


def test_edge_exists_only_below_full_capacity():
    w, x = sb.build_people(6000, seed=3)
    ages = {s: sc.draw_ages(len(w), s) for s in sc.AGE_SEEDS}
    lo = edges_for(w, x, ages, 0.10, 0.0, 10.0)       # 0.85/0.90 = 94% -> an edge
    hi = edges_for(w, x, ages, 0.20, 0.0, 10.0)       # 0.85/0.80 = 106% -> none
    assert lo["one_day_flag"] == "" and hi["one_day_flag"] == "censored", (lo, hi)
    assert lo["one_day"] > edges_for(w, x, ages, 0.0, 0.0, 10.0)["one_day"]
    print(f"[ok] w=10% has an edge ({lo['one_day']:.3f}), w=20% has none, and the edge rises with w")


def test_cap_removes_the_asked_share_from_the_top():
    _, x = sb.build_people(6000, seed=3)
    for share in (0.168, 0.277):
        cap = cap_for_share(x, share)
        got = 1 - np.minimum(x, cap).sum() / x.sum()
        assert abs(got - share) < 1e-4, (share, got)
        assert np.median(np.minimum(x, cap)) <= np.median(x)
    assert cap_for_share(x, 0.168) > cap_for_share(x, 0.277)
    print("[ok] the cap removes 16.8% and 27.7% of wants, and a larger share needs a lower cap")


def test_combine():
    assert abs(combine(0.1) - 0.1) < 1e-12
    assert abs(combine(0.1, 0.1) - 0.19) < 1e-12
    assert combine(0.1, 0.1) < 0.2
    print("[ok] shares combine by what is left: 10% and 10% is 19%")


def test_high_is_not_below_low():
    o, k = sectors()
    lo, hi = class_a_hours(o, k, 0)[1], class_a_hours(o, k, 1)[1]
    assert 0 < lo < hi < ANCHOR, (lo, hi)
    assert class_b_hours(o, k, 0) < class_b_hours(o, k, 1)
    assert class_b_hours(o, k, 1, domestic=True) < class_b_hours(o, k, 1)
    print(f"[ok] class A: {lo:.1f} h low < {hi:.1f} h high; class B on US hours is below class B on all hours")


def run_tests():
    for f in (test_typed_rows_equal_the_note, test_combine, test_high_is_not_below_low,
              test_cap_removes_the_asked_share_from_the_top,
              test_edge_exists_only_below_full_capacity,
              test_control_reproduces_published_edges):
        f()
    print("\nAll self-tests passed.")


# =============================================================================

def arith(o, k):
    print(f"sector hours: {o['total']:.1f} h a person, scaled by {k:.4f} to the {ANCHOR:.0f} h anchor")
    for n, v in o["bought"].items():
        print(f"  {n:<36}{v:7.1f} h a person   {v * k:7.1f} h of the 1,380")
    print(f"  hours worked inside the US        {o['worked_in_us_total']:7.1f} h a person   "
          f"{o['worked_in_us_total'] * k:7.1f} h of the 1,380 "
          f"({100 * o['worked_in_us_total'] / o['worked_total']:.1f}%)")
    money = sum(o["worked"].values()) * k
    print(f"\nL3  hours worked in finance, insurance, real estate, renting and business services "
          f"behind US consumption: {money:.1f} h of the 1,380")
    for n, v in o["worked"].items():
        print(f"      {n:<28}{v * k:7.1f} h   inside the US {o['worked_in_us'][n] * k:6.1f} h")
    print(f"    class B high as written: {ROWS['money'][2] * ANCHOR:.0f} h  ->  L3 "
          f"{'HOLDS' if money >= ROWS['money'][2] * ANCHOR else 'FAILS'}")

    print("\nCLASS A, hours of the 1,380")
    for case, tag in ((0, "low"), (1, "high")):
        parts, tot = class_a_hours(o, k, case)
        print(f"  {tag:<5}" + "  ".join(f"{n} {v:.1f}" for n, v in parts.items())
              + f"  | sum {tot:.1f} h = {100 * tot / ANCHOR:.1f}%")
    print("  food, the four corners (share x base):")
    for case, tag in ((0, "14%"), (1, "29%")):
        for wide, bt in ((False, "food at home"), (True, "with hotels and restaurants")):
            print(f"    {tag} of {bt:<28}{class_a_hours(o, k, case, food_wide=wide)[0]['food']:6.1f} h")

    print("\nCLASS B, hours of the 1,380 (after 1 h added back)")
    for case, tag in ((0, "low"), (1, "high")):
        print(f"  {tag:<5}as the row is written {class_b_hours(o, k, case):6.1f} h "
              f"({100 * class_b_hours(o, k, case) / ANCHOR:.1f}%)   "
              f"on US hours only {class_b_hours(o, k, case, domestic=True):6.1f} h "
              f"({100 * class_b_hours(o, k, case, domestic=True) / ANCHOR:.1f}%)")

    cs = cases(o, k)
    print("\nTHE CASES")
    print(f"  {'case':<40}{'w':>7}{'hours of 1,380':>16}{'h a unit':>10}{'capacity share':>16}"
          f"{'world ratio':>13}")
    for n, c in cs.items():
        w = c["w"]
        print(f"  {n:<40}{100 * w:6.1f}%{ANCHOR * w:14.1f} h{13.80 * (1 - w):10.2f}"
              f"{100 * CAP / (1 - w):15.1f}%{WORLD_HAVE / (WORLD_NEED_US * (1 - w)):13.3f}")
    print(f"  thresholds: 15.0% closes the US envelope; 37.5% closes the world gap by the US method.")
    print(f"  world ratio with no waste out: {WORLD_HAVE / WORLD_NEED_US:.3f}. Energy: {ENERGY} of what is needed, not computed again.")
    for tag, case in (("low", 0), ("high", 1)):
        f = ROWS["food"][1 + case] * o["bought"]["Food eaten at home"] * k / ANCHOR
        print(f"  German method (0.836) with food waste out, {tag}: hours {ANCHOR * 0.836 * (1 - f):.0f}, "
              f"world ratio {WORLD_HAVE / (WORLD_NEED_US * 0.836 * (1 - f)):.3f}")
    print("\nCLASS D, a point inside the band of hours (never added)")
    for n, c in cs.items():
        if n.startswith("A and B") and "only" not in n or n.startswith("US control"):
            w = c["w"]
            print(f"  {n:<40}hours worked now {D_NOW[0] / (1 - w):.2f}-{D_NOW[1] / (1 - w):.2f} of the need; "
                  f"with all who want work {D_ALL[0] / (1 - w):.2f}-{D_ALL[1] / (1 - w):.2f}")
    return cs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--arith", action="store_true")
    a = ap.parse_args()
    if a.test:
        run_tests(); return
    o, k = sectors()
    cs = arith(o, k)
    if a.arith:
        return
    w, x = sb.build_people()
    n = len(w)
    ages = {s: sc.draw_ages(n, s) for s in sc.AGE_SEEDS}
    print(f"\nEDGES  N={n:,} seed={sb.RNG_SEED} age seeds {sc.AGE_SEEDS} M={sc.M_PRIMARY} "
          f"CAP={CAP} (assumed)")
    res = {}
    for name, c in cs.items():
        case = 1 if "high" in name else 0
        nar, bro = (sm.NARROW, sm.BROAD) if c["w"] == 0 else basket_after(o, case, c["b"])
        print(f"\n== {name}: w {100 * c['w']:.1f}%, wants cut from the top {100 * c['top']:.1f}% | "
              f"narrow basket {nar[0]:.0f}-{nar[1]:.0f} h, broad {bro[0]:.0f}-{bro[1]:.0f} h")
        res[name] = dict(c, narrow=nar, broad=bro, floors={})
        for F in FLOORS:
            e = edges_for(w, x, ages, c["w"], c["top"], F)
            ln = (sm.lower_edge(nar[0], F), sm.lower_edge(nar[1], F))
            lb = (sm.lower_edge(bro[0], F), sm.lower_edge(bro[1], F))
            e.update(lower_narrow=ln, lower_broad=lb,
                     band_narrow=sm.open_state(ln[1], e["one_day"], e["one_day_flag"]),
                     band_broad=sm.open_state(lb[1], e["one_day"], e["one_day_flag"]),
                     band_broad_low=sm.open_state(lb[0], e["one_day"], e["one_day_flag"]))
            res[name]["floors"][F] = e
            print(f"F={F:>4g} h {e['h']:7.1f} capacity {100 * e['capshare']:6.1f}% of wants | "
                  f"one-day {sc.fmt(e['one_day'], e['one_day_flag'])} | cumulative mean {e['cum_mean']:.3f} "
                  f"sd {e['cum_sd']:.4f} {e['cum_flags']} | lower narrow {ln[0]:.3f}-{ln[1]:.3f} "
                  f"broad {lb[0]:.3f}-{lb[1]:.3f} | band narrow {e['band_narrow']}, "
                  f"broad {e['band_broad_low']} to {e['band_broad']}")
    json.dump({k2: {**v, "floors": {str(f): e for f, e in v["floors"].items()}} for k2, v in res.items()},
              open(OUT, "w"), indent=1, default=float)
    print(f"\nwrote {os.path.basename(OUT)}")


if __name__ == "__main__":
    main()
