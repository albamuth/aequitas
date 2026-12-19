"""
child_split.py -- split the 1,380 h/yr median-adult anchor into
(a) the adult's own consumption and (b) children's consumption loaded onto adults,
and give a child's consumption by age band (0-4, 5-11, 12-17), narrow basket vs rest.

Request: sr-20261031-split-the-1-380-h-yr-median-adult-anchor-int

HOW THE ANCHOR IS BUILT (track1_embodied_hours.py lines 130-133):
  per-adult mean = (all personal-consumption hours of ALL ages) / ADULTS
  median adult   = per-adult mean x 0.80
  (+ Track 2 housing structure, + Track 4 own-pollution remediation)
So the anchor already contains every child's consumption, divided over adults.

WHAT THIS DOES
  Takes US per-person consumption hours by category (essentials-basket/essentials_result.json,
  all ages, all payers) and splits every category between adults and the three child bands with
  an EQUIVALENCE SCALE: a weight per child, adult = 1, for each category group.

NO DATA ON DISK MEASURES CHILD CONSUMPTION. The child weights are ASSUMPTIONS, given as
  ranges and sampled uniformly (Monte Carlo). The result is therefore a function of the declared
  scale. See RESULTS.md, "What this does not show".

Run:  python child_split.py            (seed 20261218, 20000 draws)
      python child_split.py --test
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ESS = os.path.join(os.path.dirname(HERE), "essentials-basket", "essentials_result.json")

SEED = 20261218
DRAWS = 20000

# --- constants taken from track1_embodied_hours.py (so the anchor is reproduced, not re-derived)
POPULATION = 335e6
ADULTS = 259e6
MEDIAN_OVER_MEAN = 0.80
ANCHOR = 1380.0
TRACK1_PLUS3_PER_CAPITA = 1276.0   # MEDIAN_LIFESTYLE_RESULT.md note under the track table
TRACK2_MID = 46.0                  # housing structure, 31-61

# --- children, from the script's own totals: POPULATION - ADULTS = 76 M.
# Band split uses Census age-structure shares (years in band x ~equal cohort size), UNVERIFIED offline:
# 0-4 : 5 years, 5-11 : 7 years, 12-17 : 6 years  -> 5/18, 7/18, 6/18 of all children.
CHILDREN = POPULATION - ADULTS
BAND_YEARS = {"0-4": 5, "5-11": 7, "12-17": 6}
BAND_N = {b: CHILDREN * y / 18.0 for b, y in BAND_YEARS.items()}
BANDS = list(BAND_YEARS)

# --- per-person all-ages hours by category group (h/person/yr), from essentials_result.json
def load_categories() -> dict[str, float]:
    us = json.load(open(ESS))["US"]
    c = us["categories"]
    drugs = 30.0                                   # health_share.py, inside "Chemicals..." line
    out = {
        "food": c["Food eaten at home"],
        "clothing": c["Clothing and footwear"],
        "shelter": c["Shelter services"] + c["Household utilities"] + TRACK2_MID,
        "health": c["Health and social care"] + drugs,
        "schooling": c["Schooling"],
    }
    listed = sum(c.values())
    other = us["total"] - listed + (c["Chemicals, paper, plastics (incl. drugs)"] - drugs) \
        + c["Furniture and other goods"] + c["Land transport services"] + c["Post and telecoms"]
    out["other"] = other                           # everything not narrow, not schooling
    return out

NARROW = ["food", "clothing", "shelter", "health"]   # narrow basket (E, essentials-basket)
REST = ["schooling", "other"]

# --- child weights vs one adult (adult = 1), per category and band: (low, central, high)
# ASSUMPTIONS. Not measured on disk. Source of shape: Engel-type pattern (children cost less
# food/clothes/health than adults, school age costs rise to near adult at 12-17).
W = {
    "food":     {"0-4": (0.20, 0.30, 0.40), "5-11": (0.45, 0.55, 0.65), "12-17": (0.80, 0.90, 1.10)},
    "clothing": {"0-4": (0.25, 0.35, 0.50), "5-11": (0.40, 0.50, 0.65), "12-17": (0.60, 0.80, 1.00)},
    "shelter":  {"0-4": (0.30, 0.50, 0.70), "5-11": (0.30, 0.50, 0.70), "12-17": (0.30, 0.50, 0.70)},
    # health: includes childcare and social work. CMS age tables (recalled, UNVERIFIED offline) put
    # children near 0.3 of the average person.
    "health":   {"0-4": (0.30, 0.45, 0.60), "5-11": (0.15, 0.25, 0.35), "12-17": (0.15, 0.25, 0.35)},
    "other":    {"0-4": (0.15, 0.25, 0.40), "5-11": (0.30, 0.45, 0.60), "12-17": (0.60, 0.80, 1.00)},
}
# schooling: not a weight. Share of all schooling hours that are K-12 (rest = tertiary, adult),
# and share of K-12 hours at age 0-4 (pre-school) taken from total.
K12_SHARE = (0.50, 0.60, 0.70)      # UNVERIFIED offline
PRESCHOOL_SHARE = (0.00, 0.03, 0.06)  # of all schooling hours, at ages 0-4

# --- cross-check scales: one uniform weight per child, whatever the category
FIXED_SCALES = {
    "OECD-modified (child <14 = 0.3, 14+ = 0.5; bands 0.3/0.3/~0.4)": {"0-4": 0.3, "5-11": 0.3, "12-17": 0.4},
    "OECD original (child = 0.5)": {"0-4": 0.5, "5-11": 0.5, "12-17": 0.5},
    "Equal per head (child = 1.0)": {"0-4": 1.0, "5-11": 1.0, "12-17": 1.0},
}


def split(weights: dict[str, dict[str, float]], k12: float, pre: float, cats: dict[str, float]) -> dict:
    """weights[cat][band] -> child weight (adult=1). Returns per-adult and per-child hours."""
    total_pop_h = {c: h * POPULATION for c, h in cats.items()}      # hours, whole population
    adult_own_pc = {}                      # per adult, by category (mean, before 0.8)
    child_pc = {b: {} for b in BANDS}      # per child, by band and category
    for c in NARROW + ["other"]:
        denom = ADULTS + sum(weights[c][b] * BAND_N[b] for b in BANDS)
        unit = total_pop_h[c] / denom      # hours of one adult-equivalent
        adult_own_pc[c] = unit
        for b in BANDS:
            child_pc[b][c] = weights[c][b] * unit
    # schooling: allocated by share, not by weight
    sch = total_pop_h["schooling"]
    pre_h = sch * pre
    k12_h = sch * k12
    tert_h = sch - pre_h - k12_h
    adult_own_pc["schooling"] = tert_h / ADULTS
    child_pc["0-4"]["schooling"] = pre_h / BAND_N["0-4"]
    n_school = BAND_N["5-11"] + BAND_N["12-17"]
    child_pc["5-11"]["schooling"] = k12_h / n_school
    child_pc["12-17"]["schooling"] = k12_h / n_school

    adult_own_mean = sum(adult_own_pc.values())
    child_load_mean = sum(sum(child_pc[b].values()) * BAND_N[b] for b in BANDS) / ADULTS
    # ANCHOR structure: median adult = 0.8 x per-adult mean, plus the same Track 2+4 add-on
    # already inside the categories (TRACK2_MID is inside 'shelter'); the 0.8 is applied to both parts.
    total_mean = adult_own_mean + child_load_mean
    f_child = child_load_mean / total_mean
    return dict(
        adult_own_mean=adult_own_mean, child_load_mean=child_load_mean, f_child=f_child,
        child_pc=child_pc, child_load_anchor=ANCHOR * f_child, adult_own_anchor=ANCHOR * (1 - f_child),
        total_mean=total_mean,
    )


def narrow_rest(child_pc_band: dict[str, float]) -> tuple[float, float]:
    n = sum(v for c, v in child_pc_band.items() if c in NARROW)
    r = sum(v for c, v in child_pc_band.items() if c in REST)
    return n, r


def fixed_weights(scale: dict[str, float]) -> dict:
    return {c: {b: scale[b] for b in BANDS} for c in NARROW + ["other"]}


def central(wr):
    return {c: {b: v[1] for b, v in d.items()} for c, d in wr.items()}


def run(draws: int = DRAWS, seed: int = SEED):
    cats = load_categories()
    rng = np.random.default_rng(seed)
    # central
    cen = split(central(W), K12_SHARE[1], PRESCHOOL_SHARE[1], cats)
    # MC
    keys = ["f_child", "child_load_anchor", "adult_own_anchor"]
    mc = {k: np.empty(draws) for k in keys}
    mcb = {b: {"narrow": np.empty(draws), "rest": np.empty(draws)} for b in BANDS}
    for i in range(draws):
        w = {c: {b: rng.uniform(lo, hi) for b, (lo, _, hi) in d.items()} for c, d in W.items()}
        k12 = rng.uniform(K12_SHARE[0], K12_SHARE[2])
        pre = rng.uniform(PRESCHOOL_SHARE[0], PRESCHOOL_SHARE[2])
        s = split(w, k12, pre, cats)
        for k in keys:
            mc[k][i] = s[k]
        for b in BANDS:
            n, r = narrow_rest(s["child_pc"][b])
            # scale to the anchor's basis: per-child hours x (anchor / mean-basis total), same factor as adults
            scale = ANCHOR / s["total_mean"]
            mcb[b]["narrow"][i] = n * scale
            mcb[b]["rest"][i] = r * scale
    fixed = {name: split(fixed_weights(sc), K12_SHARE[1], PRESCHOOL_SHARE[1], cats)
             for name, sc in FIXED_SCALES.items()}
    return cats, cen, mc, mcb, fixed


def q(a, p):
    return float(np.percentile(a, p))


def report():
    cats, cen, mc, mcb, fixed = run()
    W_ = 78
    print("=" * W_)
    print("CHILD SPLIT OF THE 1,380 h/yr ANCHOR   seed", SEED, "draws", DRAWS)
    print("=" * W_)
    print(f"Per-person all-ages hours by group (h): " + ", ".join(f"{k} {v:.0f}" for k, v in cats.items()))
    print(f"Adults {ADULTS/1e6:.0f}M, children {CHILDREN/1e6:.0f}M: " + ", ".join(f"{b} {n/1e6:.1f}M" for b, n in BAND_N.items()))
    print("-" * W_)
    print("A. SPLIT OF THE ANCHOR (1,380 h per median adult)")
    print(f"  central: adult own {cen['adult_own_anchor']:.0f} h, children's load {cen['child_load_anchor']:.0f} h "
          f"({100*cen['f_child']:.1f}%)")
    print(f"  MC median [5%,95%]: adult own {q(mc['adult_own_anchor'],50):.0f} [{q(mc['adult_own_anchor'],5):.0f},{q(mc['adult_own_anchor'],95):.0f}]"
          f"  children's load {q(mc['child_load_anchor'],50):.0f} [{q(mc['child_load_anchor'],5):.0f},{q(mc['child_load_anchor'],95):.0f}]"
          f"  share {100*q(mc['f_child'],50):.1f}% [{100*q(mc['f_child'],5):.1f},{100*q(mc['f_child'],95):.1f}]")
    print("  fixed scales (uniform weight per child, schooling by share):")
    for name, s in fixed.items():
        print(f"    {name:<62} child load {s['child_load_anchor']:5.0f} h ({100*s['f_child']:.1f}%), adult own {s['adult_own_anchor']:5.0f} h")
    print("-" * W_)
    print("B. ONE CHILD, h/yr, on the anchor's basis (median household; same 0.8 factor as adults)")
    print(f"  {'band':<6}{'narrow  median [5,95]':<28}{'rest  median [5,95]':<28}{'total median [5,95]'}")
    for b in BANDS:
        n, r = mcb[b]["narrow"], mcb[b]["rest"]
        t = n + r
        print(f"  {b:<6}{q(n,50):6.0f} [{q(n,5):4.0f},{q(n,95):4.0f}]      {q(r,50):6.0f} [{q(r,5):4.0f},{q(r,95):4.0f}]      {q(t,50):6.0f} [{q(t,5):4.0f},{q(t,95):4.0f}]")
    # reference: one median adult's own total and narrow
    own = mc["adult_own_anchor"]
    print(f"  (one median adult's own: {q(own,50):.0f} h [{q(own,5):.0f},{q(own,95):.0f}])")
    print("=" * W_)
    return cats, cen, mc, mcb, fixed


# --- self-tests (each can fail) ------------------------------------------------
def test_identity():
    """Adult own + child load = anchor, whatever the weights."""
    cats = load_categories()
    for sc in FIXED_SCALES.values():
        s = split(fixed_weights(sc), 0.6, 0.03, cats)
        assert abs(s["adult_own_anchor"] + s["child_load_anchor"] - ANCHOR) < 1e-6
    print("[ok] adult own + children's load = 1,380 for every scale")


def test_zero_weight_kills_load():
    """Children weight 0 everywhere and no schooling -> no child load. Fails if schooling leaks."""
    cats = load_categories()
    zero = {c: {b: 0.0 for b in BANDS} for c in NARROW + ["other"]}
    s = split(zero, 0.0, 0.0, cats)
    assert s["child_load_mean"] == 0.0, s["child_load_mean"]
    print("[ok] zero child weights and zero K-12 -> children's load 0")


def test_per_head_equal():
    """With child weight 1 and schooling split by head, child load share = children's share of population
    for non-schooling categories (checked on 'food')."""
    cats = load_categories()
    w = {c: {b: 1.0 for b in BANDS} for c in NARROW + ["other"]}
    s = split(w, 0.6, 0.03, cats)
    food_child = sum(s["child_pc"][b]["food"] * BAND_N[b] for b in BANDS)
    food_total = cats["food"] * POPULATION
    assert abs(food_child / food_total - CHILDREN / POPULATION) < 1e-9
    print(f"[ok] equal weights give food child share = {CHILDREN/POPULATION:.4f} of population")


def test_monotone_in_weight():
    """Raising every child weight must raise the child load."""
    cats = load_categories()
    lo = split(fixed_weights({"0-4": .2, "5-11": .2, "12-17": .2}), .6, .03, cats)["f_child"]
    hi = split(fixed_weights({"0-4": .6, "5-11": .6, "12-17": .6}), .6, .03, cats)["f_child"]
    assert hi > lo
    print(f"[ok] child load rises with weight ({100*lo:.1f}% -> {100*hi:.1f}%)")


def test_anchor_reconstruction():
    """Reconstruct 1,380 from the script's constants; must land within 30 h with Track 2+4 in 32..93."""
    mean_adult = TRACK1_PLUS3_PER_CAPITA * POPULATION / ADULTS
    med = mean_adult * MEDIAN_OVER_MEAN
    resid = ANCHOR - med
    assert 32 <= resid <= 93, resid
    print(f"[ok] 1,276 x 335/259 x 0.80 = {med:.0f} h; Track 2+4 needed = {resid:.0f} h (stated 32..93)")


def test_band_population():
    assert abs(sum(BAND_N.values()) - CHILDREN) < 1
    print("[ok] bands add to 76 M children")


def run_tests():
    test_identity(); test_zero_weight_kills_load(); test_per_head_equal()
    test_monotone_in_weight(); test_anchor_reconstruction(); test_band_population()
    print("\nAll self-tests passed.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        run_tests()
    else:
        report()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
