"""
Producer-owned instruments (route a) against a credited third-party reader
(route b), hours per kg of output, producer scale 1e2..1e7 kg/yr.

Request sr-20261026-for-a-small-producer-of-an-early-leaving-co-.

MODEL (every number is declared, none is in Foundations):
  Route a: k boundaries, each H hours per year (resolution_tax.py default 40).
           per-kg = k*H / Q.   Producer affordability (resolution_tax.py rule):
           it can fund cuts only if S * Q * L_PER_KG >= k*H.
  Route b: the independent meter is hardware of the same class, so each
           boundary still costs f*H hours a year (f = hardware share of H).
           The reader does s visits a year. A visit costs T/D hours of travel
           (T round trip, shared by D producers on the round) plus r hours
           reading each of k meters. Reader hours are credited work (Foundations
           2.3, 4.2: a service, evidence is the receiver's confirmation) and so
           are a real cost in hours, which is why they are counted.
           s = max(s_min, p*Q/B): a floor of s_min visits, rising with output
           when a fraction p of batches (size B kg) is sampled.
           per-kg = (k*f*H + s*(T/D + k*r)) / Q.

Run:  python reader_route.py            # tables, then self-tests
      python reader_route.py --test
"""
from __future__ import annotations

import argparse
import math
import random
import statistics as st
import sys

SEED = 20261217
H = 40.0
S_AFFORD = 0.02
L_PER_KG = 0.05
Q_LO, Q_HI = 1e2, 1e7
DEFAULT = dict(f=0.5, T=3.0, D=5.0, r=0.5, s_min=4.0, p=0.05, B=1000.0)


def route_a_total(k, H=H):
    return k * H


def route_a_per_kg(q, k, H=H):
    return route_a_total(k, H) / q


def affordable_a(q, k, H=H):
    return S_AFFORD * q * L_PER_KG >= k * H


def visits(q, s_min, p, B):
    return max(s_min, p * q / B)


def route_b_total(q, k, *, f, T, D, r, s_min, p, B, H=H):
    s = visits(q, s_min, p, B)
    return k * f * H + s * (T / D + k * r)


def route_b_per_kg(q, k, **kw):
    return route_b_total(q, k, **kw) / q


def cross_scale(k, *, f, T, D, r, s_min, p, B, H=H):
    """Scale where (b) = (a). None if no cross inside [Q_LO, Q_HI].
    Below it (b) is cheaper, above it (a). Bisect on the sign of b - a."""
    def d(q):
        return route_b_total(q, k, f=f, T=T, D=D, r=r, s_min=s_min, p=p, B=B, H=H) - route_a_total(k, H)
    lo, hi = Q_LO, Q_HI
    dlo, dhi = d(lo), d(hi)
    if dlo >= 0 and dhi >= 0:
        return None          # (b) never cheaper
    if dlo < 0 and dhi < 0:
        return None          # (b) cheaper everywhere
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if (d(mid) < 0) == (dlo < 0):
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def cross_closed_form(k, *, f, T, D, r, p, B, H=H, **_):
    """Valid where the sampled-fraction term, not the floor, sets the visits."""
    return k * (1 - f) * H * B / (p * (T / D + k * r))


def grid():
    return [10 ** (2 + 0.5 * i) for i in range(11)]


def monte_carlo(k, n=20000, seed=SEED):
    rng = random.Random(seed)
    crosses, none_never, none_always = [], 0, 0
    for _ in range(n):
        prm = dict(
            f=rng.uniform(0.25, 0.75),
            T=rng.uniform(1.0, 6.0),
            D=math.exp(rng.uniform(math.log(2), math.log(10))),
            r=rng.uniform(0.25, 1.0),
            s_min=rng.choice([2.0, 4.0, 12.0]),
            p=math.exp(rng.uniform(math.log(0.01), math.log(0.2))),
            B=math.exp(rng.uniform(math.log(100), math.log(10000))),
        )
        c = cross_scale(k, **prm)
        if c is not None:
            crosses.append(c)
        else:
            q_mid = Q_LO
            if route_b_total(q_mid, k, **prm) >= route_a_total(k):
                none_never += 1
            else:
                none_always += 1
    return crosses, none_never, none_always, n


def q_(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p * len(xs)))]


# ---------------------------------------------------------------------------
# Self-tests. Each can fail.
# ---------------------------------------------------------------------------

def test_a_at_100kg():
    v = route_a_per_kg(100, 1)
    assert abs(v - 0.40) < 1e-9, v
    return "route a at 100 kg/yr, k=1 reads 0.40 h/kg"


def test_closed_form_matches_bisection():
    # choose params where the sampled term sets visits at the cross
    prm = dict(f=0.5, T=3.0, D=5.0, r=0.5, s_min=4.0, p=0.05, B=1000.0)
    for k in (1, 3):
        c = cross_scale(k, **prm)
        cf = cross_closed_form(k, **prm)
        assert abs(c - cf) / cf < 1e-6, (k, c, cf)
    return "bisected cross equals closed form k(1-f)HB / (p(T/D+kr)) at k=1,3"


def test_cross_is_a_real_cross():
    prm = dict(DEFAULT)
    c = cross_scale(1, **prm)
    below = route_b_per_kg(c / 3, 1, **prm) < route_a_per_kg(c / 3, 1)
    above = route_b_per_kg(c * 3, 1, **prm) > route_a_per_kg(c * 3, 1)
    assert below and above, (below, above)
    return "b cheaper at a third of the cross, a cheaper at three times it"


def test_negative_control_all_hardware():
    """If the meter is the whole 40 h (f=1) and the reader costs anything,
    route b can never be cheaper, so no cross. Fails if the model lets b win."""
    prm = dict(DEFAULT)
    prm["f"] = 1.0
    assert cross_scale(1, **prm) is None
    for q in grid():
        assert route_b_per_kg(q, 1, **prm) > route_a_per_kg(q, 1)
    return "with f=1 route b is dearer at every scale on the grid, no cross"


def test_free_reader_always_wins_when_f_below_1():
    prm = dict(DEFAULT)
    prm.update(T=0.0, r=0.0)
    for q in grid():
        assert route_b_per_kg(q, 1, **prm) < route_a_per_kg(q, 1)
    return "with a free reader and f=0.5, b is cheaper at every scale (cross is the reader's cost)"


def test_k_moves_cross_up_but_under_2x():
    prm = dict(DEFAULT)
    c1, c3 = cross_scale(1, **prm), cross_scale(3, **prm)
    assert c1 < c3 < 2 * c1, (c1, c3)
    return f"cross k=1 {c1:.3g}, k=3 {c3:.3g}, ratio {c3 / c1:.2f}"


def test_affordability_threshold():
    # S*Q*0.05 >= 40  ->  Q >= 40,000
    assert not affordable_a(39_999, 1) and affordable_a(40_000, 1)
    return "producer can afford one own cut from 40,000 kg/yr (2% of labour at 0.05 h/kg)"


TESTS = [test_a_at_100kg, test_closed_form_matches_bisection, test_cross_is_a_real_cross,
         test_negative_control_all_hardware, test_free_reader_always_wins_when_f_below_1,
         test_k_moves_cross_up_but_under_2x, test_affordability_threshold]


def run_tests():
    print("\nSELF-TESTS\n" + "-" * 78)
    failed = 0
    for t in TESTS:
        try:
            print(f"  PASS  {t()}")
        except AssertionError as e:
            print(f"  FAIL  {t.__name__}: {e}")
            failed += 1
    print(f"-" * 78 + f"\n  {len(TESTS) - failed}/{len(TESTS)} passed\n")
    return failed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        sys.exit(1 if run_tests() else 0)

    print(f"seed {SEED}; defaults {DEFAULT}; H={H} h/cut; affordability S={S_AFFORD}, L={L_PER_KG} h/kg")
    for k in (1, 3):
        print(f"\n1. HOURS PER KG, k={k} boundary(ies)\n" + "-" * 78)
        print(f"{'Q kg/yr':>10} {'a h/kg':>11} {'b h/kg':>11} {'b/a':>7} {'visits/yr':>10} {'a affordable':>13}")
        for q in grid():
            ak, bk = route_a_per_kg(q, k), route_b_per_kg(q, k, **DEFAULT)
            print(f"{q:>10.3g} {ak:>11.3e} {bk:>11.3e} {bk / ak:>7.2f} "
                  f"{visits(q, DEFAULT['s_min'], DEFAULT['p'], DEFAULT['B']):>10.1f} "
                  f"{str(affordable_a(q, k)):>13}")
        c = cross_scale(k, **DEFAULT)
        print(f"  CROSS at defaults, k={k}: {c:.4g} kg/yr")
        print(f"  absolute hours a year at the cross: a {route_a_total(k):.1f} h, "
              f"b {route_b_total(c, k, **DEFAULT):.1f} h")

    print("\n2. ONE-AT-A-TIME SENSITIVITY of the cross, k=1\n" + "-" * 78)
    sweeps = dict(f=[0.25, 0.5, 0.75, 0.9], T=[1, 3, 6], D=[2, 5, 10], r=[0.25, 0.5, 1.0],
                  s_min=[2, 4, 12], p=[0.01, 0.05, 0.2], B=[100, 1000, 10000])
    for key, vals in sweeps.items():
        out = []
        for v in vals:
            prm = dict(DEFAULT); prm[key] = float(v)
            c = cross_scale(1, **prm)
            out.append(f"{key}={v}: {('none' if c is None else f'{c:.3g}')}")
        print("  " + "   ".join(out))

    print("\n3. MONTE CARLO over the uncertain inputs (20,000 draws each)\n" + "-" * 78)
    for k in (1, 3):
        cr, never, always, n = monte_carlo(k)
        print(f"  k={k}: cross inside 1e2..1e7 in {len(cr) / n:.1%}; b never cheaper {never / n:.1%}; "
              f"b cheaper everywhere {always / n:.1%}")
        if cr:
            print(f"        cross kg/yr p10 {q_(cr, .1):.3g}  median {st.median(cr):.3g}  p90 {q_(cr, .9):.3g}")

    print("\n4. DECLARED-OUTCOME CHECKS\n" + "-" * 78)
    r2 = route_b_per_kg(1e7, 1, **DEFAULT) / route_a_per_kg(1e7, 1)
    c1, c3 = cross_scale(1, **DEFAULT), cross_scale(3, **DEFAULT)
    cr1 = monte_carlo(1)
    print(f"  O1 a@1e2 = {route_a_per_kg(100, 1):.3f} h/kg (declared 0.40)")
    print(f"  O2 b/a @1e7 = {r2:.1f} (declared 5..30)")
    print(f"  O3 cross k=1 = {c1:.4g} (declared 1e5..1e6): {'HOLD' if 1e5 <= c1 <= 1e6 else 'FAIL'}")
    print(f"  O5 cross k=3/k=1 = {c3 / c1:.2f} (declared 1..2)")
    print(f"  O6 share with cross = {len(cr1[0]) / cr1[3]:.1%} (declared >= 70%): "
          f"{'HOLD' if len(cr1[0]) / cr1[3] >= 0.7 else 'FAIL'}")
    sys.exit(1 if run_tests() else 0)


if __name__ == "__main__":
    main()
