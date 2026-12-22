"""Sweep the two single-number assumptions of the 1,380 h median-adult anchor.

Request sr-20261110-sweep-the-two-single-number-assumptions-medi.

The anchor (MEDIAN_LIFESTYLE_RESULT.md, anchor-file/median_lifestyle_anchor.json):
  anchor = (EXIOBASE domestic + EXIOBASE foreign) per capita
           x (population / adults) x median/mean   + Track 2 + Track 4
Inputs read from track3_result.json: domestic 671.235, foreign 604.943 h/capita.
Track 1 (BLS ERM, 612 h/capita at 1,800 h/job) is only the cross-check in the stated
build, so hours-per-job is INERT in the stated build. Basis B swaps the ERM figure in
for the EXIOBASE domestic figure, which is the only path by which hours/job can act.

Run:   python 06-simulation/anchor-sweep/sweep.py          (seed 20261221)
Tests: python 06-simulation/anchor-sweep/sweep.py --test
"""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T3 = json.load(open(os.path.join(HERE, "..", "median-lifestyle", "track3_result.json")))
DOM_EXIO = T3["domestic_h_per_capita"]      # 671.235
FOR_EXIO = T3["foreign_h_per_capita"]       # 604.943
ERM_DOM = 612.0                             # Track 1 ERM mean h/capita at 1,800 h/job
POP_PER_ADULT = 335.0 / 259.0               # TRACK3.md
H0, M0 = 1800.0, 0.80
ANCHOR0 = 1380.0
# Track 2 + Track 4 at the stated point: whatever is left of 1,380 after Tracks 1+3.
T24_0 = ANCHOR0 - (DOM_EXIO + FOR_EXIO) * POP_PER_ADULT * M0
# The files' own stated ranges: T2 31-61, T4 1-32.
T24_LOW, T24_HIGH = 31 + 1, 61 + 32

SEED = 20261221
SHOCK_AT_1380 = 0.19
NARROW_TOP = 655 / 3650
BROAD_BOTTOM = 826 / 3650

BANDS = {  # (low, high)
    "H_narrow": (1700.0, 1900.0),   # OECD US ~1,811; part-time pulls the all-job mean down
    "H_wide": (1600.0, 2000.0),
    "M_narrow": (0.80, 0.90),       # 0.80 assumed; 0.86 measured (middle fifth, hours), 0.85 spending
    "M_wide": (0.75, 0.95),         # 0.75: the survey misses the rich, so true ratio can be lower
}


def anchor(h=H0, m=M0, basis="A", t24=None):
    """basis A = as built (hours/job inert). basis B = ERM domestic replaces EXIOBASE domestic."""
    dom = DOM_EXIO if basis == "A" else ERM_DOM * h / H0
    base_t24 = T24_0 if t24 is None else t24
    # Track 4 converts dollars to hours with jobs x hours/job, and uses median/mean itself.
    t4_part = 14.0 * (h / H0) * (m / M0) if basis == "B" else 0.0
    t24v = base_t24 + (t4_part - 14.0 if basis == "B" else 0.0)
    return (dom + FOR_EXIO) * POP_PER_ADULT * m + t24v


def shock_rate(a):
    return SHOCK_AT_1380 * a / ANCHOR0


def flip_anchor(rate):
    return rate / SHOCK_AT_1380 * ANCHOR0


def corners(hb, mb, basis):
    vals = [anchor(h, m, basis) for h in hb for m in mb]
    return min(vals), max(vals)


def monte_carlo(hb, mb, basis, n=100000):
    rng = random.Random(SEED)
    xs = sorted(anchor(rng.uniform(*hb), rng.uniform(*mb), basis) for _ in range(n))
    return xs[int(.05 * n)], xs[n // 2], xs[int(.95 * n)]


def run():
    print(f"T2+T4 at stated point (back-solved): {T24_0:.1f} h   (files' own range {T24_LOW}-{T24_HIGH})")
    print(f"anchor(1800, 0.80, A) = {anchor():.1f}   anchor(1800,0.80,B) = {anchor(basis='B'):.1f}")
    f1, f2 = flip_anchor(NARROW_TOP), flip_anchor(BROAD_BOTTOM)
    print(f"\nFLIP POINTS: narrow top 655/3650 = {NARROW_TOP:.5f} -> anchor {f1:.1f} h"
          f" ; broad bottom 826/3650 = {BROAD_BOTTOM:.5f} -> anchor {f2:.1f} h")
    print(f"stated 1,350-1,400 -> shock rate {shock_rate(1350):.4f} - {shock_rate(1400):.4f}")
    print("\nONE AT A TIME")
    for basis in "AB":
        for k, (lo, hi) in BANDS.items():
            if k.startswith("H"):
                a, b = anchor(lo, M0, basis), anchor(hi, M0, basis)
            else:
                a, b = anchor(H0, lo, basis), anchor(H0, hi, basis)
            print(f"  basis {basis}  {k:9s} {lo:g}-{hi:g}: anchor {a:7.1f} .. {b:7.1f}  (swing {abs(b-a):.1f} h)")
    print("\nJOINT (both assumptions, corners) and Monte Carlo 5/50/95 pct, uniform draws")
    out = {}
    for basis in "AB":
        for tag in ("narrow", "wide"):
            hb, mb = BANDS["H_" + tag], BANDS["M_" + tag]
            lo, hi = corners(hb, mb, basis)
            p5, p50, p95 = monte_carlo(hb, mb, basis)
            inside = lo >= 1350 and hi <= 1400
            print(f"  basis {basis} {tag:6s}: low {lo:7.1f}  high {hi:7.1f} | MC {p5:7.1f} / {p50:7.1f} / {p95:7.1f}"
                  f" | inside 1,350-1,400: {inside} | rate {shock_rate(lo):.4f}-{shock_rate(hi):.4f}"
                  f" | contains narrow flip {f1:.0f}: {lo<=f1<=hi} | broad flip {f2:.0f}: {lo<=f2<=hi}")
            out[f"{basis}_{tag}"] = (lo, hi, p5, p50, p95)
    # What value of m alone reaches each flip, and the stated bounds
    print("\nSINGLE-ASSUMPTION INVERSIONS (basis A, H inert)")
    for name, tgt in (("1,350", 1350), ("1,400", 1400), ("narrow flip", f1), ("broad flip", f2)):
        m = (tgt - T24_0) / ((DOM_EXIO + FOR_EXIO) * POP_PER_ADULT)
        print(f"  median/mean needed for anchor {tgt:7.1f} ({name}): {m:.4f}")
    print("\nT2+T4 range alone at stated m, H (basis A):",
          f"{anchor(t24=T24_LOW):.1f} .. {anchor(t24=T24_HIGH):.1f}")
    return out


def test():
    ok = 0
    def check(name, cond):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + name)
        assert cond, name
        ok += 1
    check("1: stated point reproduces 1,380 h", abs(anchor() - 1380) < 0.01)
    check("2: hours/job is inert in basis A (swing under 0.5 h)",
          abs(anchor(1600) - anchor(2000)) < 0.5)
    check("3: hours/job moves basis B (swing over 50 h across 1,600-2,000)",
          abs(anchor(2000, basis="B") - anchor(1600, basis="B")) > 50)
    check("4: shock rate at 1,380 is 0.19", abs(shock_rate(1380) - 0.19) < 1e-12)
    check("5: flip anchors invert the rate", abs(shock_rate(flip_anchor(NARROW_TOP)) - NARROW_TOP) < 1e-12
          and abs(shock_rate(flip_anchor(BROAD_BOTTOM)) - BROAD_BOTTOM) < 1e-12)
    check("6: median/mean is monotone up", anchor(m=0.9) > anchor(m=0.8) > anchor(m=0.7))
    lo, hi = corners(BANDS["H_narrow"], BANDS["M_narrow"], "A")
    check("7: the narrow band is not a point (test can fail the stated range)", hi - lo > 10)
    check("8: wrong-input canary: a typed 0.5 median/mean must leave 1,350-1,400",
          not (1350 <= anchor(m=0.5) <= 1400))
    print(f"{ok} self-tests passed")


if __name__ == "__main__":
    test() if "--test" in sys.argv else run()
