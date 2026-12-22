#!/usr/bin/env python3
"""
self_pledge_race.py -- arm D: bound people self-pledge, the network republishes rho.

Request sr-20261107-self-pledge-race-on-the-kappa-tied-ledger-of.
Extends pledge_band_kappa.py (arms A, B, C set backing from outside).
Declared before running in SELF_PLEDGE_DECLARED.md.

One round:
    1. rho_r is published.
    2. Cumulative path, M yearly periods, every period: accrue; every person the
       gate binds (room < request) raises their own backing P to
       (D + request)/rho_r - C, capped at their pledge budget C (earned credit).
       Backing only rises (A3). Unbound people pledge nothing.
    3. The network takes the P schedule of step 2, freezes it, and finds the
       highest rho at which every period rations (admitted <= R_max). That is
       rho_{r+1}.
Repeat until rho and final p stop moving.

Run:  python self_pledge_race.py [--test]
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import stable_band as sb                                    # noqa: E402
import stable_band_cumulative as sc                         # noqa: E402
import stable_band_kappa as sk                              # noqa: E402
from gate import Kernel, Dials, Conformance                 # noqa: E402

KAPPA = sk.KAPPA_ANCHOR
FLOORS = (2.0, 10.0, 14.0)
AGE_SEEDS = (11, 12)
M = sc.M_PRIMARY
BASKET_BROAD = (826.0, 965.0)
MAX_ROUNDS = 60
CONV = 1e-3


def _kernel(w, ages, F, rho):
    k = Kernel(len(w), sb.credit_rate(w, F), Dials(rho=float(rho), floor_h=float(F)))
    k.C = F * 365.0 * ages
    k.D = sc.PAST_RATE * ages
    return k


def path_respond(w, x, ages, F, rho, M=M, cap_frac=1.0):
    """Self-pledging path. Returns (admitted per period, P schedule [M, n], C final, bound counts)."""
    k = _kernel(w, ages, F, rho)
    req = x * KAPPA * 365.0
    out = np.empty(M)
    sched = np.empty((M, len(w)))
    nbound = np.empty(M, int)
    for t in range(M):
        k.accrue(days=365.0)
        need = (k.D + req) / rho - k.C                    # backing that covers the request
        bound = need > k.P + 1e-12
        newP = np.minimum(np.maximum(k.P, need), cap_frac * k.C)
        k.P = np.maximum(k.P, np.where(bound, newP, k.P))  # only the bound pledge; only upward
        sched[t] = k.P
        nbound[t] = int(bound.sum())
        room_before = np.maximum(k.room(), 0.0)
        adm, _ = k.consume(req)
        if np.any(adm > room_before + 1e-6):
            raise AssertionError("admitted more than the gate allowed")
        Conformance.ic7_day_is_24_hours(k)
        Conformance.credit_only_rises(k)
        Conformance.debit_only_rises(k)
        Conformance.pledged_room_is_backed(k)
        out[t] = adm.sum() / (KAPPA * 365.0)
    return out, sched, k.C.copy(), nbound


def path_frozen(w, x, ages, F, rho, sched):
    """Same world with the backing schedule held fixed (what the network sees)."""
    k = _kernel(w, ages, F, rho)
    req = x * KAPPA * 365.0
    out = np.empty(len(sched))
    for t in range(len(sched)):
        k.accrue(days=365.0)
        k.P = sched[t].copy()
        adm, _ = k.consume(req)
        Conformance.pledged_room_is_backed(k)
        out[t] = adm.sum() / (KAPPA * 365.0)
    return out


def edge_frozen(w, x, ages, F, sched, R):
    return sc.bisect_edge(lambda r: path_frozen(w, x, ages, F, r, sched).max() <= R)


def race(w, x, ages, F, R, rho0, cap_frac=1.0, max_rounds=MAX_ROUNDS):
    """Iterate to a fixed point. Returns a dict of history and the final state."""
    rho = rho0
    hist = []
    prev_p = None
    conv = None
    for r in range(1, max_rounds + 1):
        adm, sched, C, nb = path_respond(w, x, ages, F, rho, cap_frac=cap_frac)
        p_end = sched[-1].sum() / C.sum()
        p_1 = sched[0].sum() / (F * 365.0 * ages + sb.credit_rate(w, F) * 365.0).sum()
        rho_next, flag = edge_frozen(w, x, ages, F, sched, R)
        hist.append(dict(round=r, rho=rho, p_end=p_end, p_1=p_1, admitted_max=adm.max(),
                         admitted_end=adm[-1], bound_1=nb[0], bound_end=nb[-1],
                         rho_next=rho_next, flag=flag))
        if prev_p is not None and abs(rho_next - rho) < CONV and abs(p_end - prev_p) < CONV:
            conv = r
            rho = rho_next
            break
        prev_p = p_end
        rho = rho_next
    adm, sched, C, nb = path_respond(w, x, ages, F, rho, cap_frac=cap_frac)
    return dict(hist=hist, converged_round=conv, rho=rho, adm=adm, sched=sched, C=C, nbound=nb)


def decile_left(C, P, key):
    """Share of pledge budget left to direct (C-P)/C, bottom and top decile of `key`."""
    order = np.argsort(key)
    n = len(key)
    d = n // 10
    lo, hi = order[:d], order[-d:]
    f = lambda idx: float((C[idx] - P[idx]).sum() / C[idx].sum())
    return f(lo), f(hi)


# =============================================================================
# self-tests -- each can fail
# =============================================================================

def _small():
    return sk.setup(6000, 3)


def test_high_rho_nobody_pledges():
    w, x, _, R = _small()
    ages = sc.draw_ages(len(w), 11)
    adm, sched, C, nb = path_respond(w, x, ages, 10.0, 4.0, M=10)
    assert sched.max() == 0.0 and nb.sum() == 0, (sched.max(), nb.sum())
    print("[ok] at rho = 4 the gate binds nobody and nobody pledges")


def test_only_bound_people_pledge_and_cap_holds():
    w, x, _, R = _small()
    ages = sc.draw_ages(len(w), 11)
    rho = 0.2
    adm, sched, C, nb = path_respond(w, x, ages, 10.0, rho, M=20)
    assert nb[0] > 0, "test needs a binding gate"
    assert np.all(sched <= C + 1e-6), "P above pledge budget C"
    assert np.all(np.diff(sched, axis=0) >= -1e-9), "backing fell"
    assert (sched[0] == 0.0).any() and (sched[0] > 0.0).any()
    k = _kernel(w, ages, 10.0, rho)
    k.accrue(days=365.0)
    req = x * KAPPA * 365.0
    must = (k.D + req) > rho * k.C + 1e-9
    assert np.array_equal(sched[0] > 0, must), "pledgers are not exactly the bound people"
    assert not np.any((~must) & (sched[0] > 0)), "an unbound person pledged"
    print(f"[ok] only bound people pledge ({nb[0]} of {len(w)}), P <= C, backing never falls")


def test_frozen_replay_matches_response_path():
    w, x, _, R = _small()
    ages = sc.draw_ages(len(w), 11)
    adm, sched, C, nb = path_respond(w, x, ages, 10.0, 0.25, M=15)
    rep = path_frozen(w, x, ages, 10.0, 0.25, sched)
    assert np.allclose(adm, rep, rtol=1e-9, atol=1e-6), (adm[:3], rep[:3])
    print("[ok] replaying the recorded backing at the same rho gives the same admitted path")


def test_zero_backing_edge_matches_the_published_edge():
    w, x, _, R = _small()
    ages = sc.draw_ages(len(w), 11)
    z = np.zeros((20, len(w)))
    a, _ = edge_frozen(w, x, ages, 10.0, z, R)
    b, _ = sc.edge_cumulative(w, x, ages, 10.0, KAPPA, R, M=20)
    assert abs(a - b) < 1e-3, (a, b)
    print(f"[ok] frozen edge with P = 0 equals stable_band_kappa's cumulative edge ({a:.3f})")


def test_full_backing_edge_is_half_the_edge_ENTAILED():
    """Entailed by P <= C. Checks the code, says nothing about the economy."""
    w, x, _, R = _small()
    ages = sc.draw_ages(len(w), 11)
    rate = sb.credit_rate(w, 10.0)
    sched = np.array([10.0 * 365.0 * ages + rate * 365.0 * (t + 1) for t in range(20)])
    a, _ = edge_frozen(w, x, ages, 10.0, sched, R)
    b, _ = sc.edge_cumulative(w, x, ages, 10.0, KAPPA, R, M=20)
    assert abs(a - b / 2) < 2e-3, (a, b / 2)
    print(f"[ok] P = C everywhere halves the edge: {a:.3f} = {b:.3f}/2 (entailed)")


def test_the_race_moves_rho_and_can_fail_to_move_it():
    """A race with cap 0 (nobody may pledge) must stay at the p = 0 edge; with cap 1 it must fall."""
    w, x, _, R = _small()
    ages = sc.draw_ages(len(w), 11)
    r0, _ = edge_frozen(w, x, ages, 10.0, np.zeros((M, len(w))), R)
    none = race(w, x, ages, 10.0, R, r0, cap_frac=0.0, max_rounds=5)
    full = race(w, x, ages, 10.0, R, r0, cap_frac=1.0, max_rounds=40)
    assert abs(none["rho"] - r0) < 2e-3, (none["rho"], r0)
    assert full["rho"] < r0 - 0.01, (full["rho"], r0)
    assert full["rho"] >= r0 / 2 - 2e-3, (full["rho"], r0 / 2)
    print(f"[ok] cap 0 stays at {none['rho']:.3f}; cap 1 falls to {full['rho']:.3f} (floor {r0/2:.3f})")


def test_fixed_point_rations():
    w, x, _, R = _small()
    ages = sc.draw_ages(len(w), 11)
    r0, _ = edge_frozen(w, x, ages, 10.0, np.zeros((M, len(w))), R)
    res = race(w, x, ages, 10.0, R, r0, max_rounds=60)
    assert res["converged_round"] is not None, "did not converge"
    assert res["adm"].max() <= R * 1.002, (res["adm"].max(), R)
    print(f"[ok] converged in {res['converged_round']} rounds; peak admitted {res['adm'].max():,.0f} <= R {R:,.0f}")


def run_tests():
    for fn in (test_high_rho_nobody_pledges,
               test_only_bound_people_pledge_and_cap_holds,
               test_frozen_replay_matches_response_path,
               test_zero_backing_edge_matches_the_published_edge,
               test_full_backing_edge_is_half_the_edge_ENTAILED,
               test_the_race_moves_rho_and_can_fail_to_move_it,
               test_fixed_point_rations):
        fn()
    print("\nAll self-tests passed.")


# =============================================================================

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--sens", action="store_true", help="cap-fraction sensitivity")
    ap.add_argument("--out", default=None, help="also write the transcript to this file")
    a = ap.parse_args()
    if a.test:
        run_tests()
        return
    if a.out:
        class _Tee:
            def __init__(self, f):
                self.f, self.o = f, sys.stdout

            def write(self, t):
                self.o.write(t)
                self.f.write(t)

            def flush(self):
                self.o.flush()
                self.f.flush()
        sys.stdout = _Tee(open(a.out, "w", encoding="utf-8"))
    w, x, _, R = sk.setup()
    n = len(w)
    print(f"N={n:,} seed={sb.RNG_SEED} kappa={KAPPA:.4f} R_max={R:,.0f} wants={x.sum():,.0f} "
          f"M={M} age seeds {AGE_SEEDS} conv<{CONV}")
    caps = (1.0, 0.5) if a.sens else (1.0,)
    summary = []
    for cap in caps:
        print(f"\n######## pledge-budget cap = {cap:g} x earned credit ########")
        for F in FLOORS:
            for s in AGE_SEEDS:
                ages = sc.draw_ages(n, s)
                r0, _ = edge_frozen(w, x, ages, F, np.zeros((M, n)), R)
                res = race(w, x, ages, F, R, r0, cap_frac=cap)
                print(f"\n-- F={F:g} age seed {s}: start rho_0 = {r0:.3f} (p=0 edge), entailed floor rho*/2 = {r0/2:.3f}")
                print(f"{'rnd':>3} {'rho':>7} {'p_end':>6} {'p_1':>6} {'bound_1':>8} {'bound_end':>9} "
                      f"{'peak/R':>7} {'rho_next':>8}")
                for h in res["hist"]:
                    print(f"{h['round']:>3} {h['rho']:>7.4f} {h['p_end']:>6.3f} {h['p_1']:>6.3f} "
                          f"{h['bound_1']:>8} {h['bound_end']:>9} {h['admitted_max']/R:>7.3f} "
                          f"{h['rho_next']:>8.4f}{'  *' if h['flag'] else ''}")
                C, P = res["C"], res["sched"][-1]
                rho = res["rho"]
                p_end = P.sum() / C.sum()
                p_1 = res["sched"][0].sum() / (F * 365.0 * ages + sb.credit_rate(w, F) * 365.0).sum()
                allow = rho * F * 365.0
                lo_c, hi_c = decile_left(C, P, C)
                rate = sb.credit_rate(w, F)
                lo_r, hi_r = decile_left(C, P, rate)
                nb = res["nbound"]
                order = np.argsort(C)
                dd = n // 10
                print(f"   absolute, per person at period {M}: bottom decile by C has C = {C[order[:dd]].mean():,.0f} h, "
                      f"left {(C - P)[order[:dd]].mean():,.0f} h; top decile C = {C[order[-dd:]].mean():,.0f} h, "
                      f"left {(C - P)[order[-dd:]].mean():,.0f} h; all: C {C.mean():,.0f} h, left {(C - P).mean():,.0f} h")
                print(f"FINAL F={F:g} seed {s}: converged_round={res['converged_round']} rho={rho:.4f} "
                      f"p_end={p_end:.3f} p_1={p_1:.3f} peak={res['adm'].max():,.0f} (R {R:,.0f})")
                print(f"   P=0 allowance rho*F*365 = {allow:,.0f} h/yr vs broad basket {BASKET_BROAD[0]:.0f}-{BASKET_BROAD[1]:.0f}"
                      f" ({'below' if allow < BASKET_BROAD[0] else 'inside' if allow < BASKET_BROAD[1] else 'above'})")
                print(f"   people ever backed at end {int((P > 0).sum()):,} of {n:,}; bound in last period {int(nb[-1]):,}")
                print(f"   budget left (C-P)/C: bottom decile by C {lo_c:.3f}, top {hi_c:.3f}; "
                      f"by credit rate: bottom {lo_r:.3f}, top {hi_r:.3f}")
                summary.append((cap, F, s, res["converged_round"], r0, rho, p_end, p_1, allow, lo_c, hi_c, lo_r, hi_r))
    print("\n== SUMMARY: cap, F, ageseed, rounds, rho0, rho_final, p_end, p_1, allowance, left_bottom_C, left_top_C, left_bottom_rate, left_top_rate")
    for s in summary:
        print(f"cap {s[0]:g} F {s[1]:>4g} s{s[2]} rounds {s[3]} rho0 {s[4]:.3f} rho {s[5]:.4f} p_end {s[6]:.3f} "
              f"p_1 {s[7]:.3f} allow {s[8]:,.0f} left_bot_C {s[9]:.3f} left_top_C {s[10]:.3f} "
              f"left_bot_rate {s[11]:.3f} left_top_rate {s[12]:.3f}")
    print("\n(* = bisection flag: edge at grid floor or censored)")


if __name__ == "__main__":
    main()
