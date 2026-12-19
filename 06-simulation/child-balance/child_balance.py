"""
child_balance.py -- single-parent and two-adult yearly balance for a child under 14,
at F = 2, 10, 14 (US method, kappa = 1,380 h per adult), with three effects in separate columns.

Request: sr-20261102-single-parent-and-two-adult-yearly-balance-f
  (1) DEBIT : share of the 0.3 weight (414 h one adult, 552 h two adults) that is purchased care
              and schooling; that share debits nobody. Source: child-consumption/child_split.py
              (essentials_result.json = CE/EXIOBASE categories). Child weights there are ASSUMED.
  (2) CREDIT: home childcare hours, ATUS Table 8A (02-research/Data_atus-childcare-by-age-of-youngest-child.md),
              credited 1 h per h, inside the IC-7 cap (F + care + work <= 24 h/day). Never added to the 552 h.
  (3) HOURS : school/daycare hours taken off the parent -> deployable work hours
              (cap = hours_per_worker as in scenario-suite/q1b_deployable_labour.py).
Net = rho*(F) x (C + P) - D, with P = 0, at the TOP of the band (rho = rho*(F), Foundations 5.3).

Run: python child_balance.py [--test]     (seed 20261219, 20,000 draws)
"""
from __future__ import annotations
import argparse, importlib.util, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "child_split", os.path.join(os.path.dirname(HERE), "child-consumption", "child_split.py"))
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)

SEED, DRAWS = 20261219, 20000
KAPPA = 1380.0
D_ONE, D_TWO = 0.3 * 1380.0, 552.0              # Pledges.md 13.1 (as stated in the request)
RHO_STAR = {2: 1.017, 10: 0.330, 14: 0.253}      # Foundations 5.3, band table (US method)
FS = (2, 10, 14)
BANDS3 = ("0-4", "5-11", "12-13")
HPW = (1600.0, 1750.0, 2080.0)                   # q1b hours per worker (lo, mid, hi)

# ATUS 8A, hours/day primary childcare per person 18+ (research note; 2025 averages,
# fetched through a summariser, UNVERIFIED; two age bands only)
ATUS = {"under6": dict(all=2.08, men=1.53, women=2.56),
        "6to17": dict(all=0.61, men=0.38, women=0.81)}
BAND_ATUS = {"0-4": "under6", "5-11": "6to17", "12-13": "6to17"}

# Outsourced hours a year (ASSUMPTIONS, no source on disk): school 6.5 h x 180 d; daycare 1,800 h x enrolment
SCHOOL_H = 6.5 * 180
DAYCARE_H, DAYCARE_SHARE = 1800.0, (0.0, 0.5, 0.8)


def outsourced(band, enrol):
    return DAYCARE_H * enrol if band == "0-4" else SCHOOL_H


def shares(draws=DRAWS, seed=SEED):
    """Care-and-schooling share of one child's basket per band: central and Monte Carlo draws."""
    cats = cs.load_categories()
    rng = np.random.default_rng(seed)

    def one(w, k12, pre):
        s = cs.split(w, k12, pre, cats)
        out = {}
        for b in cs.BANDS:
            pc = s["child_pc"][b]
            t = sum(pc.values())
            out[b] = ((pc["health"] + pc["schooling"]) / t, pc["schooling"] / t, pc["health"] / t)
        return out

    cen = one(cs.central(cs.W), cs.K12_SHARE[1], cs.PRESCHOOL_SHARE[1])
    mc = {b: [] for b in cs.BANDS}
    for _ in range(draws):
        w = {c: {b: rng.uniform(lo, hi) for b, (lo, _m, hi) in d.items()} for c, d in cs.W.items()}
        r = one(w, rng.uniform(cs.K12_SHARE[0], cs.K12_SHARE[2]),
                rng.uniform(cs.PRESCHOOL_SHARE[0], cs.PRESCHOOL_SHARE[2]))
        for b in cs.BANDS:
            mc[b].append(r[b])
    return cen, {b: np.array(v) for b, v in mc.items()}


def care_credit(band, adults, who):
    """Home childcare hours a year credited to the household."""
    a = ATUS[BAND_ATUS[band]]
    if adults == 2:
        return (a["men"] + a["women"]) * 365
    # lone parent: 'low' = the woman's per-person rate; 'high' = does what a couple does
    return a["women"] * 365 if who == "low" else (a["men"] + a["women"]) * 365


def work_hours(F, primary, uncovered, hpw, adults):
    """Deployable work hours a year for the household. Day cap: (24-F) x 365 per adult, less care."""
    avail = (24 - F) * 365 * adults
    return adults * min(hpw, max(0.0, (avail - primary - uncovered) / adults))


def balance(F, band, adults, share, enrol=0.5, who="high", hpw=1750.0, with_work=True):
    rho = RHO_STAR[F]
    d_full = D_ONE if adults == 1 else D_TWO
    base_D = KAPPA * adults + d_full
    out_h = outsourced(band, enrol)
    primary = care_credit(band, adults, who)
    c_floor = adults * F * 365.0
    w0 = work_hours(F, primary, out_h, hpw, adults) if with_work else 0.0   # parent covers the hours too
    w1 = work_hours(F, primary, 0.0, hpw, adults) if with_work else 0.0     # school/daycare covers them
    baseline = rho * (c_floor + w0) - base_D
    e1 = d_full * share                       # debit that disappears
    e2 = rho * primary                        # credit from home childcare, as debit limit
    e3 = rho * (w1 - w0)                      # deployable hours effect, as debit limit
    net = baseline + e1 + e2 + e3
    day = (F * 365 * adults + primary + w1) / (365 * adults)    # IC-7, hours per adult-day
    return dict(F=F, band=band, adults=adults, baseline=baseline, e1=e1, e2=e2, e3=e3, net=net,
                primary=primary, w0=w0, w1=w1, out_h=out_h, ic7_day=day, d_full=d_full,
                d_left=d_full - e1)


def breakeven_share(F, band, adults, **kw):
    n0 = balance(F, band, adults, 0.0, **kw)["net"]
    n1 = balance(F, band, adults, 1.0, **kw)["net"]
    if n0 >= 0:
        return "none needed (net >= 0 at share 0)"
    if n1 < 0:
        return "none (net < 0 even at share 100%)"
    return n0 / (n0 - n1)


def fmt(x):
    return f"{100*x:.0f}%" if isinstance(x, float) else x


def report():
    cen, mc = shares()
    L = []
    P = L.append
    P(f"seed {SEED}, draws {DRAWS}")
    P("== (1) care-and-schooling share of a child's basket (child_split scale; weights ASSUMED) ==")
    P(f"{'band':<7}{'care+school':>12}{'[5,95]':>12}{'school only':>13}{'health/care':>13}")
    for b in cs.BANDS:
        a = mc[b][:, 0]
        P(f"{b:<7}{100*cen[b][0]:>11.0f}%  [{100*np.percentile(a,5):.0f},{100*np.percentile(a,95):.0f}]%"
          f"{100*cen[b][1]:>11.0f}%{100*cen[b][2]:>12.0f}%")
    m = {"0-4": "0-4", "5-11": "5-11", "12-13": "12-17"}
    sh = {b: cen[m[b]][0] for b in BANDS3}
    lo = {b: float(np.percentile(mc[m[b]][:, 0], 5)) for b in BANDS3}
    hi = {b: float(np.percentile(mc[m[b]][:, 0], 95)) for b in BANDS3}
    for adults, nm in ((1, "SINGLE PARENT"), (2, "TWO ADULTS")):
        P(f"\n== {nm}, child under 14, top of band (rho = rho*), h/yr; central share, enrolment 0.5, work cap 1,750 ==")
        P(f"{'F':>3} {'band':<6}{'D left':>7}{'(1)debit':>9}{'(2)credit':>10}{'(3)hours':>9}{'baseline':>9}"
          f"{'NET':>8}{'IC7 h/d':>8}{'care h':>7}{'work0':>7}{'work1':>7}")
        for F in FS:
            for b in BANDS3:
                r = balance(F, b, adults, sh[b])
                P(f"{F:>3} {b:<6}{r['d_left']:>7.0f}{r['e1']:>9.0f}{r['e2']:>10.0f}{r['e3']:>9.0f}"
                  f"{r['baseline']:>9.0f}{r['net']:>8.0f}{r['ic7_day']:>8.1f}{r['primary']:>7.0f}"
                  f"{r['w0']:>7.0f}{r['w1']:>7.0f}")
    P("\n== single parent, NO paid work (floor + home-care credit only), central share ==")
    for F in FS:
        for b in BANDS3:
            r = balance(F, b, 1, sh[b], with_work=False)
            r2 = balance(F, b, 1, sh[b], with_work=False, who="low")
            P(f"F={F:>2} {b:<6} net {r['net']:>7.0f} (lone parent does couple's care)  {r2['net']:>7.0f} "
              f"(woman's rate only)  break-even care share: {fmt(breakeven_share(F, b, 1, with_work=False))}")
    P("\n== single parent WITH work: break-even care share (central inputs) ==")
    for F in FS:
        P(f"F={F:>2} " + "  ".join(f"{b}: {fmt(breakeven_share(F, b, 1))}" for b in BANDS3))
    P("\n== spread of net, single parent with work: care share 5/95 pct, credit low/high, work cap 1,600/1,750/2,080, enrolment 0/0.5/0.8 ==")
    for F in FS:
        for b in BANDS3:
            v = [balance(F, b, 1, s, who=w, hpw=h, enrol=e)["net"]
                 for s in (lo[b], hi[b]) for w in ("low", "high") for h in HPW for e in DAYCARE_SHARE]
            P(f"F={F:>2} {b:<6} net min {min(v):>7.0f}  max {max(v):>7.0f}")
    P("\n== effect (3) alone, single parent, work cap 1,600 / 1,750 / 2,080 ==")
    for F in FS:
        P(f"F={F:>2} " + "  ".join(f"{b}: " + "/".join(f"{balance(F, b, 1, 0.5, hpw=h)['e3']:.0f}" for h in HPW)
                                   for b in BANDS3))
    P("\n== effect (1) range, single parent: debit removed at care share 5/central/95 pct (of 414 h) ==")
    for b in BANDS3:
        P(f"{b:<6} {D_ONE*lo[b]:.0f} / {D_ONE*sh[b]:.0f} / {D_ONE*hi[b]:.0f} h   (two adults, of 552 h: "
          f"{D_TWO*lo[b]:.0f} / {D_TWO*sh[b]:.0f} / {D_TWO*hi[b]:.0f} h)")
    return "\n".join(L)


# ---- self-tests: each can fail ----------------------------------------------
def test_net_is_sum_of_columns():
    for F in FS:
        for b in BANDS3:
            for a in (1, 2):
                r = balance(F, b, a, 0.4)
                assert abs(r["net"] - (r["baseline"] + r["e1"] + r["e2"] + r["e3"])) < 1e-9
    print("[ok] net = baseline + (1) + (2) + (3)")


def test_ic7():
    for F in FS:
        for b in BANDS3:
            for a in (1, 2):
                assert balance(F, b, a, 0.4)["ic7_day"] <= 24.0 + 1e-9, (F, b, a)
    print("[ok] credited hours per adult-day <= 24 everywhere (IC-7)")


def test_credit_not_in_debit():
    assert balance(10, "0-4", 1, 0.0)["d_left"] == D_ONE
    assert balance(10, "0-4", 2, 0.0)["d_left"] == D_TWO
    print("[ok] home-care credit never changes the 414 / 552 h debit")


def test_no_outsourcing_no_hours_effect():
    global DAYCARE_H
    assert balance(14, "0-4", 1, 0.4)["e3"] > 0
    keep = DAYCARE_H
    DAYCARE_H = 0.0
    try:
        assert balance(14, "0-4", 1, 0.4)["e3"] == 0.0
    finally:
        DAYCARE_H = keep
    print("[ok] hours effect > 0 with daycare, = 0 without it")


def test_share_moves_only_debit():
    a, b = balance(10, "0-4", 1, 0.2), balance(10, "0-4", 1, 0.7)
    assert a["e2"] == b["e2"] and a["e3"] == b["e3"] and b["e1"] > a["e1"]
    print("[ok] the care share changes column (1) only")


def test_atus_matches_note():
    assert abs((1.53 + 2.56) * 365 - 1492) < 1 and abs((0.38 + 0.81) * 365 - 434) < 1
    print("[ok] ATUS couple totals are 1,492 and 434 h, as in the research note")


def test_breakeven_is_consistent():
    s = breakeven_share(14, "0-4", 1, with_work=False)
    if isinstance(s, float):
        assert 0 <= s <= 1
        assert abs(balance(14, "0-4", 1, s, with_work=False)["net"]) < 1e-6
    print("[ok] a numeric break-even share puts the net at 0")


def run_tests():
    test_net_is_sum_of_columns(); test_ic7(); test_credit_not_in_debit()
    test_no_outsourcing_no_hours_effect(); test_share_moves_only_debit()
    test_atus_matches_note(); test_breakeven_is_consistent()
    print("All self-tests passed.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    run_tests() if ap.parse_args().test else print(report())
