"""
redefine.py -- how far does a defensible change in BEA's secondary-product
redefinition assumption move colsum(ERM) x PCE, the Track 1 base of the 1,380 h/yr anchor?

METHOD
  1. Rebuild the BLS ERM from BEA's 2023 MAKE and USE tables under the industry-technology
     assumption (ITA): ERM = diag(e) . D (I - B D)^-1, B = U g^-1, D = V q^-1.  Fit e (jobs per
     $ of industry output) row by row.  The rebuild is checked against the published ERM.
  2. Change the secondary-product treatment.  A "secondary" cell is MAKE[i, j] where commodity j is
     not industry i's largest product.  Redefinition moves a fraction theta of that output, with the
     inputs and jobs of the commodity's own home industry, out of i and into the home industry
     (BEA's by-product technology).  theta = 0 is the ITA baseline.  Total jobs and total output
     are held fixed.
  3. Recompute colsum(ERM) . PCE for every setting and report the move against the baseline.

Run:   python 06-simulation/bea-redefinition/redefine.py            (full run, seed 20261129)
       python 06-simulation/bea-redefinition/redefine.py --test     (self-tests)
Reads 06-simulation/data/ in place. Writes only RESULTS_numbers.json in this folder.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import zipfile

import numpy as np
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")
SEED = 20261129
AVG_ANNUAL_HOURS = 1800.0   # same constants as track1_embodied_hours.py
POPULATION = 335e6
ADULTS = 259e6
MEDIAN_OVER_MEAN = 0.80
ANCHOR = 1380.0
TRACK1_PUBLISHED = 633.0     # h/yr, median adult, domestic (ANCHOR_UNDER_NO_DIVISION.md section 1)


# ----------------------------------------------------------------------------- loading
def _sheet(zf, n):
    wb = openpyxl.load_workbook(io.BytesIO(zf.read(n)), read_only=True, data_only=True)
    ws = wb["2023"] if "2023" in wb.sheetnames else wb[wb.sheetnames[0]]
    return [r for r in ws.iter_rows(values_only=True)]


def load_all():
    z = zipfile.ZipFile(os.path.join(DATA, "io_full.zip"))
    V = np.array([[float(x) for x in r[1:]] for r in _sheet(z, "IONom/NOMINAL_MAKE.xlsx")[1:] if r[0] is not None])
    us = [r for r in _sheet(z, "IONom/NOMINAL_USE.xlsx")[1:] if r[0] is not None]
    U = np.array([[float(x or 0) for x in r[1:]] for r in us])[:176, :176]
    erm = list(csv.reader(open(os.path.join(DATA, "erm_full", "NOMINAL_DOMEMPREQ_2023.csv"))))[1:]
    ERM = np.array([[float(x) for x in r[1:]] for r in erm])
    wb = openpyxl.load_workbook(os.path.join(DATA, "io", "NOMINAL_FDAGG.xlsx"), read_only=True, data_only=True)
    rows = [r for r in wb["2023"].iter_rows(values_only=True)]
    pce = np.array([float(r[1]) for r in rows[1:] if r[0] not in (None, "SECTORNUMBER")])
    assert V.shape == U.shape == ERM.shape == (176, 176) and len(pce) == 176
    names = json.load(open(os.path.join(DATA, "erm_sector_names.json")))
    return V, U, ERM, pce, {int(k): v for k, v in names.items()}


# ----------------------------------------------------------------------------- core model
def total_requirements(V, U):
    """Industry-by-commodity total requirements under the industry-technology assumption."""
    g, q = V.sum(1), V.sum(0)
    B = U / g[None, :]
    D = V / q[None, :]
    n = V.shape[0]
    return D @ np.linalg.inv(np.eye(n) - B @ D)


def colsum_jobs(V, U, J):
    """colsum of (diag(e) . TR) where e = J / g.  J = jobs per industry, any unit."""
    g = V.sum(1)
    e = J / g
    return (e[:, None] * total_requirements(V, U)).sum(0)


def redefine(V, U, J, theta, tau=0.0, home="largest", cell_theta=None, cap="none"):
    """Move secondary output to its home industry, with the home industry's inputs and jobs/$.

    theta      fraction of each secondary cell moved (0 = baseline, 1 = full by-product technology)
    tau        only cells with V[i,j]/g_i >= tau count as secondary
    home       'largest'  -> the one industry that makes most of commodity j
               'weighted' -> every industry whose main product is j, in proportion to its output of j
    cell_theta optional matrix of per-cell fractions (overrides theta)
    Total output and total jobs are conserved.
    """
    n = V.shape[0]
    g = V.sum(1)
    e = J / g
    B = U / g[None, :]
    primary = V.argmax(1)                       # main commodity of each industry
    share = np.zeros((n, n))                    # share[j, h]: how commodity j's secondary output is homed
    if home == "largest":
        for j in range(n):
            share[j, V[:, j].argmax()] = 1.0
    else:
        for j in range(n):
            mk = np.array([V[h, j] if primary[h] == j else 0.0 for h in range(n)])
            share[j] = mk / mk.sum() if mk.sum() > 0 else np.eye(n)[V[:, j].argmax()]
    Vn, Un = V.copy(), U.copy()
    Jn = J.copy()
    for i in range(n):
        sec = [j for j in range(n) if j != primary[i] and V[i, j] > 0 and V[i, j] / g[i] >= tau]
        if not sec:
            continue
        th = np.array([theta if cell_theta is None else cell_theta[i, j] for j in sec])
        out = th * V[i, sec]                                         # output moved, per secondary cell
        moves = []                                                   # (h, j, amount)
        for j, o in zip(sec, out):
            for h in np.nonzero(share[j])[0]:
                if h != i and o * share[j, h] > 0:
                    moves.append((h, j, o * share[j, h]))
        if not moves:
            continue
        in_out = sum(B[:, h] * a for h, _, a in moves)               # inputs leaving i, by commodity
        jobs_out = sum(e[h] * a for h, _, a in moves)
        out_tot = sum(a for _, _, a in moves)
        # Output and jobs may never go below zero in industry i: scale the whole move for i.
        # The input side depends on `cap`:
        #   'none'  -- inputs may go negative in i (BEA's own redefinition leaves such cells; the net is kept)
        #   'clip'  -- inputs taken out of i are clipped at what i uses; only what was taken out is added to h
        #   'all'   -- the whole move is scaled down until no input goes negative (almost always scales to 0)
        with np.errstate(divide="ignore", invalid="ignore"):
            s = min(1.0,
                    J[i] / jobs_out if jobs_out > 0 else np.inf,
                    0.999 * g[i] / out_tot if out_tot > 0 else np.inf)
            if cap == "all":
                s = min(s, np.min(np.where(in_out > 0, U[:, i] / in_out, np.inf)))
        if cap == "clip":
            take = np.minimum(in_out * s, U[:, i])                     # inputs actually removed from i
            den = in_out * s
            frac = np.divide(take, den, out=np.zeros_like(den), where=den > 0)   # share of each input that could move
        for h, j, a in moves:
            a *= s
            Vn[i, j] -= a
            Vn[h, j] += a
            if cap == "clip":
                Un[:, i] -= B[:, h] * a * frac
                Un[:, h] += B[:, h] * a * frac
            else:
                Un[:, i] -= B[:, h] * a
                Un[:, h] += B[:, h] * a
            Jn[i] -= e[h] * a
            Jn[h] += e[h] * a
    return Vn, Un, Jn


def hours(V, U, J, pce):
    """(total jobs in millions, mean hours per capita, Track-1 median adult hours)."""
    jobs_m = float((pce * colsum_jobs(V, U, J)).sum()) * 1000.0 / 1e6
    h = jobs_m * 1e6 * AVG_ANNUAL_HOURS
    return jobs_m, h / POPULATION, h / ADULTS * MEDIAN_OVER_MEAN


def fit_baseline(V, U, ERM):
    """Fit e_i per industry so that diag(e).TR(ITA) matches the published ERM; return J = e*g and fit error."""
    act = np.where((V.sum(1) > 0) & (V.sum(0) > 0))[0]
    Va, Ua, Ea = V[np.ix_(act, act)], U[np.ix_(act, act)], ERM[np.ix_(act, act)]
    TR = total_requirements(Va, Ua)
    e = (Ea * TR).sum(1) / (TR * TR).sum(1)
    err = np.linalg.norm(e[:, None] * TR - Ea) / np.linalg.norm(Ea)
    return act, e * Va.sum(1), err, TR, Ea


# ----------------------------------------------------------------------------- run
def secondary_share(V, tau=0.0):
    g = V.sum(1)
    primary = V.argmax(1)
    sec = V.copy()
    sec[np.arange(len(g)), primary] = 0
    sec[sec / g[:, None] < tau] = 0
    return float(sec.sum() / V.sum())


def full_run():
    rng = np.random.default_rng(SEED)
    V0, U0, ERM, pce0, names = load_all()
    act, J, fit_err, TR, Ea = fit_baseline(V0, U0, ERM)
    V, U, pce = V0[np.ix_(act, act)], U0[np.ix_(act, act)], pce0[act]
    dropped_pce = float(pce0.sum() - pce.sum())
    out = {"seed": SEED, "active_sectors": int(len(act)), "dropped_pce_musd": dropped_pce, "fit_frobenius_error": float(fit_err)}

    pub_cs = Ea.sum(0)
    pub_jobs_m = float((pce * pub_cs).sum()) * 1000 / 1e6
    pub_h_cap = pub_jobs_m * 1e6 * AVG_ANNUAL_HOURS / POPULATION
    base = hours(V, U, J, pce)
    out["published"] = {"jobs_m": pub_jobs_m, "h_per_cap": pub_h_cap,
                        "track1_median_adult": pub_jobs_m * 1e6 * AVG_ANNUAL_HOURS / ADULTS * MEDIAN_OVER_MEAN}
    out["baseline_rebuilt"] = {"jobs_m": base[0], "h_per_cap": base[1], "track1_median_adult": base[2]}
    out["baseline_vs_published_pct"] = 100 * (base[0] / pub_jobs_m - 1)
    out["secondary_share_of_output"] = {str(t): secondary_share(V, t) for t in (0.0, 0.01, 0.05, 0.10)}

    grid = []
    for cap in ("none", "clip", "all"):
      for home in ("largest", "weighted"):
        for tau in (0.0, 0.01, 0.05, 0.10):
            for theta in (0.0, 0.25, 0.5, 0.75, 1.0):
                Vn, Un, Jn = redefine(V, U, J, theta, tau, home, cap=cap)
                r = hours(Vn, Un, Jn, pce)
                grid.append({"cap": cap, "home": home, "tau": tau, "theta": theta, "jobs_m": r[0], "track1": r[2],
                             "neg_input_cells": int((Un < -1e-9).sum()),
                             "move_pct": 100 * (r[0] / base[0] - 1), "jobs_conserved": float(Jn.sum() / J.sum() - 1),
                             "output_conserved": float(Vn.sum() / V.sum() - 1)})
    out["grid"] = grid

    out["monte_carlo_move_pct"] = {}
    for cap in ("none", "clip"):
        mc = []
        for k in range(200):
            ct = rng.uniform(0, 1, V.shape)
            home = "largest" if k % 2 == 0 else "weighted"
            tau = float(rng.choice([0.0, 0.01, 0.05]))
            Vn, Un, Jn = redefine(V, U, J, 1.0, tau, home, cell_theta=ct, cap=cap)
            r = hours(Vn, Un, Jn, pce)
            mc.append(100 * (r[0] / base[0] - 1))
        mc = np.array(mc)
        out["monte_carlo_move_pct"][cap] = {"n": 200, "mean": float(mc.mean()), "sd": float(mc.std()), "min": float(mc.min()),
                                            "p05": float(np.percentile(mc, 5)), "p95": float(np.percentile(mc, 95)), "max": float(mc.max())}
    out["grid_move_pct"] = {}
    for cap in ("none", "clip", "all"):
        allmv = np.array([g["move_pct"] for g in grid if g["theta"] > 0 and g["cap"] == cap])
        out["grid_move_pct"][cap] = {"min": float(allmv.min()), "max": float(allmv.max()), "mean": float(allmv.mean())}

    # which commodities move most under full redefinition (largest home, tau=0)
    Vn, Un, Jn = redefine(V, U, J, 1.0, 0.0, "largest", cap="none")
    d = (pce * (colsum_jobs(Vn, Un, Jn) - colsum_jobs(V, U, J))) * 1000 / 1e6   # millions of jobs
    order = np.argsort(-np.abs(d))[:8]
    out["top_movers_full_redef"] = [{"sector": names.get(int(act[o]) + 1, str(act[o] + 1)), "d_jobs_m": float(d[o])} for o in order]
    out["gross_reallocation_jobs_m"] = float(np.abs(d).sum())
    return out


def report(o):
    print("active sectors", o["active_sectors"], "| PCE dropped ($M)", round(o["dropped_pce_musd"], 1))
    print("rebuild vs published ERM, Frobenius error: %.4f" % o["fit_frobenius_error"])
    p, b = o["published"], o["baseline_rebuilt"]
    print("published   : %.2f M jobs, %.1f h/cap, Track-1 median adult %.1f h" % (p["jobs_m"], p["h_per_cap"], p["track1_median_adult"]))
    print("rebuilt ITA : %.2f M jobs, %.1f h/cap, Track-1 median adult %.1f h  (%.2f%% vs published)" % (
        b["jobs_m"], b["h_per_cap"], b["track1_median_adult"], o["baseline_vs_published_pct"]))
    print("secondary share of total output by tau:", {k: round(v, 4) for k, v in o["secondary_share_of_output"].items()})
    print("\nGRID (move in PCE-embodied jobs vs ITA baseline)")
    print("cap   home      tau   theta   jobs(M)   Track1(h)   move%   negative-input-cells")
    for g in o["grid"]:
        print("%-5s %-9s %.2f  %.2f   %7.2f   %8.1f   %+.3f   %d" % (g["cap"], g["home"], g["tau"], g["theta"], g["jobs_m"], g["track1"], g["move_pct"], g["neg_input_cells"]))
    for cap, s in o["grid_move_pct"].items():
        print("\ngrid move %% (theta>0), cap=%s: min %+.3f  max %+.3f  mean %+.3f" % (cap, s["min"], s["max"], s["mean"]))
    for cap, m in o["monte_carlo_move_pct"].items():
        print("monte carlo cap=%s (200 draws, per-cell theta ~ U(0,1)): mean %+.3f sd %.3f p05 %+.3f p95 %+.3f min %+.3f max %+.3f" % (
            cap, m["mean"], m["sd"], m["p05"], m["p95"], m["min"], m["max"]))
    print("gross reallocation across commodities under full redefinition: %.2f M jobs" % o["gross_reallocation_jobs_m"])
    for t in o["top_movers_full_redef"]:
        print("   %+.3f M jobs  %s" % (t["d_jobs_m"], t["sector"][:60]))


# ----------------------------------------------------------------------------- self-tests
def _toy():
    # 2 industries, 2 commodities. Industry 0 makes mostly c0 plus some c1 (secondary). Industry 1 makes c1.
    V = np.array([[90.0, 10.0], [0.0, 100.0]])
    U = np.array([[20.0, 5.0], [10.0, 30.0]])
    J = np.array([9.0, 8.0])
    pce = np.array([30.0, 40.0])
    return V, U, J, pce


def test_ita_rebuilds_erm():
    V, U, ERM, pce, _ = load_all()
    _, _, err, _, _ = fit_baseline(V, U, ERM)
    assert err < 0.03, f"ITA rebuild error {err:.4f} not under 3%"
    print(f"[ok] ITA rebuild matches the published ERM, Frobenius error {err:.4f} (< 0.03)")


def test_alternative_reading_fits_worse():
    V, U, ERM, pce, _ = load_all()
    act, _, err, TR, Ea = fit_baseline(V, U, ERM)
    Va, Ua = V[np.ix_(act, act)], U[np.ix_(act, act)]
    g, q = Va.sum(1), Va.sum(0)
    ii = np.linalg.inv(np.eye(len(act)) - (Va / q[None, :]) @ (Ua / g[None, :]))
    e = (Ea * ii).sum(1) / (ii * ii).sum(1)
    err2 = np.linalg.norm(e[:, None] * ii - Ea) / np.linalg.norm(Ea)
    assert err2 > 2 * err, (err, err2)
    print(f"[ok] the industry-by-industry reading fits worse ({err2:.4f} vs {err:.4f}): the check can tell assumptions apart")


def test_theta_zero_is_identity():
    V, U, J, pce = _toy()
    Vn, Un, Jn = redefine(V, U, J, 0.0)
    assert np.allclose(Vn, V) and np.allclose(Un, U) and np.allclose(Jn, J)
    print("[ok] theta = 0 returns the baseline tables unchanged")


def test_conservation():
    V, U, J, pce = _toy()
    Vn, Un, Jn = redefine(V, U, J, 1.0)
    assert abs(Vn.sum() - V.sum()) < 1e-9 and abs(Jn.sum() - J.sum()) < 1e-9 and abs(Un.sum() - U.sum()) < 1e-9
    assert not np.allclose(Vn, V), "redefinition did nothing on a toy that has a secondary product"
    print("[ok] redefinition moves output and conserves total output, inputs and jobs")


def test_same_technology_changes_nothing():
    # industry 0's secondary c1 is made with the same inputs and jobs per $ as industry 1: moving it must not move the answer
    V = np.array([[90.0, 10.0], [0.0, 100.0]])
    B1 = np.array([0.1, 0.3])               # industry 1 inputs per $
    U = np.zeros((2, 2))
    U[:, 1] = B1 * 100
    U[:, 0] = np.array([0.2, 0.1]) * 90 + B1 * 10    # industry 0 = its own tech on 90 plus industry-1 tech on 10
    e1, e0 = 0.08, 0.09
    J = np.array([e0 * 90 + e1 * 10, e1 * 100])
    pce = np.array([30.0, 40.0])
    a = colsum_jobs(V, U, J)
    Vn, Un, Jn = redefine(V, U, J, 1.0)
    b = colsum_jobs(Vn, Un, Jn)
    # the baseline ITA sees industry 0 as one blob, so the two differ; the redefined is exact. The *redefined*
    # answer must equal the answer from a commodity-technology build of the same economy.
    T_c0 = np.array([0.2, 0.1])
    T = np.stack([T_c0, B1], axis=1)         # commodity c0 and c1 technology (inputs per $ of commodity)
    ex = np.linalg.inv(np.eye(2) - T)
    ecom = np.array([e0, e1])
    exact = (ecom[:, None] * ex).sum(0)
    assert np.allclose(b, exact, rtol=1e-6), (b, exact)
    assert not np.allclose(a, exact, rtol=1e-6), "baseline already exact: test cannot fail"
    print("[ok] full redefinition on a toy recovers the exact commodity-technology answer; ITA does not")


def test_cap_never_negative():
    V, U, J, pce = _toy()
    U2 = U.copy()
    U2[:, 0] = [0.0001, 0.0001]               # industry 0 has almost no inputs to give away
    Vn, Un, Jn = redefine(V, U2, J, 1.0, cap="clip")
    assert Un.min() >= -1e-12 and Jn.min() >= -1e-12 and Vn.min() >= -1e-12
    Vn2, Un2, Jn2 = redefine(V, U2, J, 1.0, cap="none")
    assert Un2.min() < -1e-6, "cap='none' was supposed to leave a negative input on this toy"
    print("[ok] cap='clip' keeps every table entry non-negative; cap='none' does not (the two arms differ)")


def run_tests():
    test_theta_zero_is_identity()
    test_conservation()
    test_same_technology_changes_nothing()
    test_cap_never_negative()
    test_alternative_reading_fits_worse()
    test_ita_rebuilds_erm()
    print("\nAll self-tests passed.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        run_tests()
        return 0
    o = full_run()
    report(o)
    json.dump(o, open(os.path.join(HERE, "RESULTS_numbers.json"), "w"), indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
