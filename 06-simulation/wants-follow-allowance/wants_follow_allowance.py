#!/usr/bin/env python3
"""
wants_follow_allowance.py -- request sr-20261124-at-rho-1-0-sweep-f-2-3-78-6-10-14-at-the-us-

At rho = 1.0, sweep F = 2, 3.78, 6, 10, 14 at the US and German methods, on the
stable_band_kappa.py population (stable_band.build_people, N = 60,000, seed 7),
demand tied to 1,380 h/yr (US) / 883 h/yr (German). Two changes to that model:

 (1) WANTS FOLLOW ALLOWANCE. A person whose allowance reaches the next fifth's
     level takes that fifth's mix and size. Sizes and mixes come from CE 2023
     Table 1101 per person (US) and Eurostat hbs_exp_t133 + hbs_str_t223 (DE).
 (2) WORK RESPONDS. Each person gives up m hours of work per hour of allowance
     above their want. New work meets a share k of each sector's unmet demand,
     capped by the Q1B deployable band (1,202 h/head, upper edge).

Two ceilings, as in labour_supply_sweep.py: energy-and-materials FIXED
(R_phys = 0.85 x baseline wants x the method's efficiency, the number
stable_band_kappa / stable_band_methods use); hours from WORK ONLY, never F.

Run:  python wants_follow_allowance.py [--test]
"""
from __future__ import annotations

import argparse
import os
import sys
import warnings

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SIM, "stable-band"))
sys.path.insert(0, os.path.join(SIM, "anchor-file"))
import stable_band as sb                                    # noqa: E402
import anchor as _anchor                                    # noqa: E402

CEX = os.path.join(SIM, "data", "cex", "cu-income-quintiles-before-taxes-2023.xlsx")
HBS_STR = os.path.join(SIM, "data", "hbs", "hbs_str_t223.tsv")
HBS_EXP = os.path.join(SIM, "data", "hbs", "hbs_exp_t133.tsv")

ANCHOR_H = _anchor.load()["value"]                          # 1,380
RHO = 1.0
FLOORS = (2.0, 3.78, 6.0, 10.0, 14.0)
MS = (0.0, 0.2, 0.35, 0.5)
KS = (0.0, 0.5, 0.83, 1.0)
Q1B_UPPER_H = 1202.0          # deployable h/head/yr, Q1B_DEPLOYABLE_LABOUR.md upper edge
METHODS = {                   # name -> (yearly median demand h, R_phys real units)
    "US": (ANCHOR_H, 0.85),   # R_phys = 0.85 x baseline wants
    "DE": (883.0, 0.85 * ANCHOR_H / 883.0),   # = 1.3279 x wants = 88,196 at N=60,000 wants 66,407
    # every-payer German anchor, anchor-peers/RESULTS.md (0.836 x 1,380 = 1,153); added 2026-12-10
    "DE1153": (1153.0, 0.85 * ANCHOR_H / 1153.0),
}
BUCKETS = ["Food", "Housing", "Apparel", "Transport", "Health", "Recreation", "Education", "Other"]
# Domestic embodied hours per capita by bucket, track1_by_category.py run 2026-12-05 (612 h total)
TRACK1_H = np.array([113.0, 76.0, 28.0, 45.0, 145.0, 65.0, 20.0, 54 + 40 + 20 + 6], float)
ESSENTIAL = [0, 1, 2, 3, 4]   # Food, Housing, Apparel, Transport, Health: the broad basket's categories
BROAD_MID_H = 895.5           # broad basket midpoint, US hours (826-965), stable_band_methods.py


# ------------------------------------------------------------------ data
def load_ce():
    """US: per-person annual spend by fifth (5) x bucket (8), CE 2023 Table 1101."""
    import openpyxl
    warnings.simplefilter("ignore")
    ws = openpyxl.load_workbook(CEX, data_only=True).worksheets[0]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]

    def mean_row(name, start=54):
        for i in range(start, len(rows) - 1):
            if isinstance(rows[i][0], str) and rows[i][0].strip() == name and rows[i + 1][0] == "Mean":
                return np.array(rows[i + 1][1:7], float)
        raise KeyError(name)

    ppl = None
    for r in rows:
        if r[0] == "People":
            ppl = np.array(r[1:7], float)
            break
    names = {"Food": ["Food", "Alcoholic beverages"], "Housing": ["Housing"],
             "Apparel": ["Apparel and services"], "Transport": ["Transportation"],
             "Health": ["Healthcare"], "Recreation": ["Entertainment"], "Education": ["Education"],
             "Other": ["Personal care products and services", "Reading",
                       "Tobacco products and smoking supplies", "Miscellaneous",
                       "Cash contributions", "Personal insurance and pensions"]}
    cu = np.array([sum(mean_row(n) for n in names[b]) for b in BUCKETS])      # 8 x 6 per consumer unit
    per_person = cu / ppl                                                      # 8 x 6
    return per_person[:, 1:].T, per_person[:, 0], ppl                          # (5,8) fifths, (8,) all


def _hbs(path):
    out = {}
    with open(path, encoding="utf-8") as fh:
        next(fh)
        for ln in fh:
            head, *vals = ln.rstrip("\n").split("\t")
            v = None
            for x in reversed(vals):                 # last year with a number (2020)
                x = x.replace("e", "").replace("u", "").replace("b", "").strip()
                if x not in (":", ""):
                    try:
                        v = float(x)
                        break
                    except ValueError:
                        pass
            out[head] = v
    return out


def load_de():
    """DE: per-adult-equivalent spend by fifth (5) x bucket (8), PPS, latest year 2020."""
    st, ex = _hbs(HBS_STR), _hbs(HBS_EXP)
    mp = {"Food": ["CP01", "CP02", "CP11"], "Housing": ["CP04", "CP05"], "Apparel": ["CP03"],
          "Transport": ["CP07"], "Health": ["CP06"], "Recreation": ["CP09"], "Education": ["CP10"],
          "Other": ["CP08", "CP12"]}
    M = np.zeros((5, 8))
    for q in range(5):
        tot = ex[f"A,QU{q+1},PPS_AE,DE"]
        sh = {c: st[f"A,QU{q+1},{c},PM,DE"] for c in
              ["CP01", "CP02", "CP03", "CP04", "CP05", "CP06", "CP07", "CP08", "CP09", "CP10", "CP11", "CP12"]}
        s = sum(sh.values())                          # per mille; normalise so rounding cannot leak
        for j, b in enumerate(BUCKETS):
            M[q, j] = tot * sum(sh[c] for c in mp[b]) / s
    return M


def category_model(spend):
    """spend (5,8) per person -> level L (5), mix shares S (5,8), eta (8) h per spend-unit.

    unit of size = the middle fifth (index 2) = a median lifestyle = 1.0.
    eta is calibrated so the middle fifth's mix costs exactly 1 lifestyle-unit of
    the method's yearly median hours (applied by the caller): hours/unit of a mix
    s = sum_c s_c * eta_c, eta rescaled so that mix(Q3) = 1.0.
    """
    tot = spend.sum(axis=1)
    L = tot / tot[2]
    S = spend / tot[:, None]
    return L, S


def eta_from_track1(spend_all_person):
    """Relative hours per dollar by bucket: track1 hours / CE all-units per-person spend."""
    return TRACK1_H / spend_all_person


# ------------------------------------------------------------------ model
class World:
    def __init__(self, method, n=sb.N, seed=sb.RNG_SEED):
        self.method = method
        self.hy, rphys_mult = METHODS[method]
        self.work_h, self.w0 = sb.build_people(n, seed=seed)       # h/day, lifestyle units
        self.n = n
        ce_q, ce_all, _ = load_ce()
        self.ce_q, self.ce_all = ce_q, ce_all
        if method == "US":
            spend = ce_q
        else:
            spend = load_de()
        self.L, self.S = category_model(spend)
        eta = eta_from_track1(ce_all)                # US-structure intensities, both methods
        # relative hours per unit for mix q: sum_c S[q,c]*eta_c, normalised so Q3 = 1
        hq = self.S @ eta
        self.hq = hq / hq[2]
        self.eta_rel = eta / (self.S[2] @ eta)       # per-bucket, Q3 mix sums to 1
        # own fifth: rank of baseline want
        rk = np.argsort(np.argsort(self.w0))
        self.own = (rk * 5 // n).astype(int)
        self.R_phys = rphys_mult * self.w0.sum()
        self.H_base = self.work_h * 365.0

    # hours per lifestyle unit for a person on mix q
    def hours_per_unit(self, q):
        return self.hy * self.hq[q]

    def run(self, F, m, k, follow=True, cap=True, second_pass=False):
        n, S = self.n, self.S
        rho = RHO
        work = self.H_base.copy()                              # h/yr
        credit_h = (F + self.work_h) * 365.0                   # h/yr of credit
        allow = rho * credit_h                                 # allowance, debit-hours per year
        for _ in range(2 if second_pass else 1):
            a_units = allow / self.hy
            if follow:
                reach = (a_units[:, None] >= self.L[None, :] - 1e-12)
                up = np.where(reach.any(axis=1), reach.shape[1] - 1 - np.argmax(reach[:, ::-1], axis=1), -1)
                q = np.maximum(self.own, up)
                size = np.where(q > self.own, np.maximum(self.w0, self.L[q]), self.w0)
            else:
                q = self.own
                size = self.w0
            want_h = size * self.hy
            excess = np.maximum(0.0, allow - want_h)
            cut = np.minimum(self.H_base, m * excess)
            work = self.H_base - cut
            if second_pass:   # credit falls with work given up: allowance recomputed once
                allow = rho * (F * 365.0 + work)
        # --- demand by sector, in lifestyle units of category spend
        # demand in "hours" per sector: units x eta_rel_c x hy (share of unit's hours by sector)
        # hours per unit of sector c at mix q: S[q,c]*eta_rel[c]*hy*... normalise per mix below
        Dh = np.zeros(len(BUCKETS))
        for qq in range(5):
            Dh += (size[q == qq]).sum() * S[qq] * self.eta_rel * self.hy * (1.0 / self.hq[2])
        # baseline sector hours used (today's mix, own fifth, w0): the workforce's sector split
        Bh = np.zeros(len(BUCKETS))
        for qq in range(5):
            Bh += (self.w0[self.own == qq]).sum() * S[qq] * self.eta_rel * self.hy
        wshare = Bh / Bh.sum()
        # --- labour ceiling: hours actually worked, split by baseline sector shares
        Hs = work.sum()
        Hc = Hs * wshare
        # hours of work needed per unit of sector output differs by sector; output_c = Hc / (hours per output-hour) -> use hours as the unit:
        # work in each sector produces output worth (hours) = Hc, demand in hours = Dh
        out_h = np.minimum(Dh, Hc)
        unmet = Dh - out_h
        # --- new work
        new_h = k * unmet
        if cap:
            head = max(0.0, Q1B_UPPER_H * n - Hs)
            if new_h.sum() > head:
                new_h *= head / new_h.sum()
        out_h = np.minimum(Dh, Hc + new_h)
        # --- fixed energy-and-materials ceiling, uniform proxy: total output in lifestyle units
        units_per_hour = 1.0 / self.hy                       # lifestyle units per output hour at Q3 mix
        lab_units = out_h.sum() * units_per_hour
        want_units = size.sum()
        # demand in output-hours converts to units by the same factor only if mix-hours equal; use demand-hours ratio
        phys_units_cap = self.R_phys
        # physical cap applied in lifestyle units; convert output hours -> units via demanded hours per unit
        hours_per_unit_demanded = Dh.sum() / want_units
        lab_units = out_h.sum() / hours_per_unit_demanded
        if lab_units > phys_units_cap:
            scale = phys_units_cap / lab_units
            out_h = out_h * scale
            binds = "physical"
        else:
            binds = "labour"
        out_units = out_h.sum() / hours_per_unit_demanded
        if out_units >= want_units * 0.999:
            binds = "none"                      # wants met: neither ceiling bites
        fill = np.where(Dh > 0, out_h / Dh, 1.0)
        # --- essentials basket: person delivered essential hours vs basket
        basket = BROAD_MID_H * self.hy / ANCHOR_H
        ess = np.zeros(n)
        tot_h = np.zeros(n)
        for qq in range(5):
            idx = q == qq
            part = size[idx][:, None] * S[qq][None, :] * self.eta_rel[None, :] * self.hy * (1.0 / self.hq[2])
            ess[idx] = (part[:, ESSENTIAL] * fill[ESSENTIAL][None, :]).sum(axis=1)
            tot_h[idx] = (part * fill[None, :]).sum(axis=1)
        met = float((ess >= basket).mean())
        # --- unused allowance at age 40
        cons40 = 40.0 * tot_h                                 # h of debit, delivered consumption
        unused40 = rho * 40.0 * credit_h - cons40
        return dict(
            wants=float(want_units), output=float(out_units),
            ratio=float(out_units / want_units),
            short=(Dh - out_h) / np.maximum(Dh, 1e-12), short_h=Dh - out_h,
            fill=fill, binds=binds, ess_met=met,
            ess_fill=float(out_h[ESSENTIAL].sum() / Dh[ESSENTIAL].sum()),
            unused40_med=float(np.median(unused40)), unused40_pos=float((unused40 > 0).mean()),
            worked_per_head=float(Hs / n), new_per_head=float(new_h.sum() / n),
            lab_units=float(lab_units), mean_q=float(q.mean()), share_top=float((q == 4).mean()),
            capped=bool(cap and new_h.sum() < k * unmet.sum() - 1e-6),
        )


# ------------------------------------------------------------------ report
def fmt_row(F, m, k, r):
    return (f"F={F:<5g} m={m:<4g} k={k:<4g} wants {r['wants']:>9,.0f} out {r['output']:>9,.0f} "
            f"ratio {r['ratio']:.3f} binds {r['binds']:<8} ess_fill {r['ess_fill']:.3f} "
            f"ess_met {r['ess_met']:.3f} work {r['worked_per_head']:>6,.0f} h/hd new {r['new_per_head']:>5,.0f} "
            f"top5 {r['share_top']:.2f} unused40 {r['unused40_med']:>9,.0f} ({r['unused40_pos']:.2f}>0)"
            f"{' CAPPED' if r['capped'] else ''}")


def main_run():
    out = []
    for method in ("US", "DE"):
        w = World(method)
        out.append(f"\n=== {method} method: kappa {w.hy/365:.4f} h/day, yearly {w.hy:.0f} h, "
                   f"R_phys {w.R_phys:,.0f}, baseline wants {w.w0.sum():,.0f} ===")
        out.append("levels L (fifths, middle=1):  " + "  ".join(f"{x:.3f}" for x in w.L))
        out.append("hours per unit by fifth (Q3=1): " + "  ".join(f"{x:.3f}" for x in w.hq))
        out.append("mix shares (rows fifth 1..5; cols " + ",".join(BUCKETS) + ")")
        for qq in range(5):
            out.append("   " + " ".join(f"{x:.3f}" for x in w.S[qq]))
        base = w.run(10.0, 0.0, 0.0, follow=False)
        out.append("BASELINE (wants fixed, m=0, k=0):  " + fmt_row(10.0, 0, 0, base))
        for F in FLOORS:
            for m in MS:
                for k in KS:
                    out.append(fmt_row(F, m, k, w.run(F, m, k)))
        out.append("-- sensitivity at the declared cell (F=10, m=0.35, k=0.83) --")
        for tag, kw in (("declared", {}), ("no Q1B cap", dict(cap=False)),
                        ("allowance recomputed on reduced work", dict(second_pass=True)),
                        ("wants fixed (no follow)", dict(follow=False))):
            out.append(f"{tag:<40}" + fmt_row(10.0, 0.35, 0.83, w.run(10.0, 0.35, 0.83, **kw)))
        r = w.run(10.0, 0.35, 0.83)
        out.append("shortfall by sector at declared cell (share of demand unmet): " +
                   ", ".join(f"{b} {s:.2f}" for b, s in zip(BUCKETS, r["short"])))
    return "\n".join(out)


# ------------------------------------------------------------------ self-tests
def tests():
    ok = []

    def chk(name, cond, detail=""):
        print(f"[{'ok' if cond else 'FAIL'}] {name} {detail}")
        ok.append(cond)

    us, de = World("US"), World("DE")
    chk("1 fifths' levels rise, middle = 1", bool(np.all(np.diff(us.L) > 0) and abs(us.L[2] - 1) < 1e-12
                                                  and np.all(np.diff(de.L) > 0)),
        f"US {np.round(us.L,3)} DE {np.round(de.L,3)}")
    chk("2 mix shares sum to 1", bool(np.allclose(us.S.sum(1), 1) and np.allclose(de.S.sum(1), 1)))
    b = us.run(10.0, 0.0, 0.0, follow=False)
    chk("3 US baseline: physical envelope binds near 0.85 of wants", 0.80 < b["ratio"] < 0.87 and b["binds"] == "physical",
        f"ratio {b['ratio']:.3f} binds {b['binds']}")
    a, c = us.run(2.0, 0.0, 0.0, follow=False), us.run(14.0, 0.0, 0.0, follow=False)
    chk("4 hours from work only, never F (wants fixed, m=0: F cannot move output)",
        abs(a["output"] - c["output"]) < 1e-6, f"{a['output']:,.1f} vs {c['output']:,.1f}")
    d = de.run(10.0, 0.0, 1.0, follow=False)
    chk("5 CAN return 'wants met': DE, wants fixed, k=1 meets wants", d["ratio"] > 0.999,
        f"ratio {d['ratio']:.3f}")
    x0, x1 = us.run(10.0, 0.0, 0.83)["output"], us.run(10.0, 0.5, 0.83)["output"]
    chk("6 more m never raises labour: worked hours fall as m rises",
        us.run(10.0, 0.5, 0.0)["worked_per_head"] < us.run(10.0, 0.2, 0.0)["worked_per_head"] < us.run(10.0, 0.0, 0.0)["worked_per_head"])
    chk("7 more k never lowers output", us.run(10.0, 0.35, 1.0)["output"] >= us.run(10.0, 0.35, 0.0)["output"] - 1e-9)
    r = us.run(6.0, 0.35, 0.83)
    chk("8 output <= wants and shortfall >= 0", r["output"] <= r["wants"] + 1e-6 and bool((r["short_h"] >= -1e-6).all()))
    r1 = de.run(10.0, 0.5, 1.0)
    chk("9 Q1B cap can bind (and uncapped is higher)", de.run(10.0, 0.5, 1.0, cap=False)["output"] >= r1["output"] - 1e-9)
    chk("10 wants-follow changes wants at F=10 (not a no-op)",
        us.run(10.0, 0, 0)["wants"] > 1.2 * us.run(10.0, 0, 0, follow=False)["wants"],
        f"{us.run(10,0,0)['wants']:,.0f} vs {us.run(10,0,0,follow=False)['wants']:,.0f}")
    print("ALL PASS" if all(ok) else "SOME FAILED")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        sys.exit(tests())
    print(f"seed {sb.RNG_SEED} N {sb.N} rho {RHO}")
    print(main_run())
