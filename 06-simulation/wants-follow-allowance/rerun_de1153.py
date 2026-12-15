#!/usr/bin/env python3
"""
rerun_de1153.py -- request sr-20261208-re-run-the-german-arm-of-wants-follow-allowa

Runs the German arm of wants_follow_allowance.py at the every-payer anchor 1,153 h/yr
(method "DE1153") beside the old 883 h run (method "DE"). Same population, rho = 1.0,
same F, m, k grid, same Q1B cap. Nothing else in the model is changed.

Run:  python rerun_de1153.py [--test]      (seed 7, N 60,000, deterministic)
"""
import argparse
import os
import sys

import numpy as np

import wants_follow_allowance as w

FLOORS, MS, KS = w.FLOORS, w.MS, w.KS


def table(old, new):
    out = []
    out.append("F      m     k    | 883h: wants   out    ratio binds    | 1153h: wants   out    ratio binds    capped | d_ratio")
    for F in FLOORS:
        for m in MS:
            for k in KS:
                a, b = old.run(F, m, k), new.run(F, m, k)
                out.append(f"{F:<6g} {m:<5g} {k:<4g} | {a['wants']:>9,.0f} {a['output']:>8,.0f} {a['ratio']:.3f} {a['binds']:<8} | "
                           f"{b['wants']:>9,.0f} {b['output']:>8,.0f} {b['ratio']:.3f} {b['binds']:<8} {str(b['capped']):<6} | {b['ratio']-a['ratio']:+.3f}")
    return "\n".join(out)


def main():
    old, new = w.World("DE"), w.World("DE1153")
    out = [f"seed {w.sb.RNG_SEED} N {w.sb.N} rho {w.RHO}",
           f"DE 883h : R_phys {old.R_phys:,.0f}  baseline wants {old.w0.sum():,.0f}  hours/unit by fifth {np.round(old.hy*old.hq,1)}",
           f"DE 1153h: R_phys {new.R_phys:,.0f}  baseline wants {new.w0.sum():,.0f}  hours/unit by fifth {np.round(new.hy*new.hq,1)}",
           f"hours per unit at top fifth: 883h {old.hy*old.hq[4]:.1f}  1153h {new.hy*new.hq[4]:.1f}  "
           f"(request: 907 x 1153/883 = {907*1153/883:.1f})",
           f"Q1B cap in units at top-fifth mix: 883h {w.Q1B_UPPER_H*new.n/(old.hy*old.hq[4]):,.0f}  1153h {w.Q1B_UPPER_H*new.n/(new.hy*new.hq[4]):,.0f}",
           ""]
    out.append("CONTROLS (wants fixed, m=0, k=0, F=10)")
    for tag, wd in (("883h", old), ("1153h", new)):
        r = wd.run(10.0, 0.0, 0.0, follow=False)
        out.append(f"  {tag}: wants {r['wants']:,.0f} out {r['output']:,.0f} ratio {r['ratio']:.3f} binds {r['binds']}")
    out.append("")
    out.append("WANTS ONLY (m=0, k=0), follow on")
    for F in FLOORS:
        a, b = old.run(F, 0, 0), new.run(F, 0, 0)
        out.append(f"  F={F:<5g} 883h wants {a['wants']:>8,.0f} out {a['output']:>8,.0f} ratio {a['ratio']:.3f} {a['binds']:<8}"
                   f" | 1153h wants {b['wants']:>8,.0f} out {b['output']:>8,.0f} ratio {b['ratio']:.3f} {b['binds']}")
    out.append("")
    out.append("DECLARED CELL ROW (m=0.35, k=0.83) by F")
    for F in FLOORS:
        a, b = old.run(F, 0.35, 0.83), new.run(F, 0.35, 0.83)
        out.append(f"  F={F:<5g} 883h out {a['output']:>8,.0f} ratio {a['ratio']:.3f} {a['binds']:<8} work {a['worked_per_head']:,.0f}+{a['new_per_head']:,.0f}"
                   f" | 1153h wants {b['wants']:>8,.0f} out {b['output']:>8,.0f} ratio {b['ratio']:.3f} {b['binds']:<8} "
                   f"work {b['worked_per_head']:,.0f}+{b['new_per_head']:,.0f} capped {b['capped']} ess_fill {b['ess_fill']:.3f}")
    out.append("")
    out.append("SENSITIVITIES at F=10, m=0.35, k=0.83 (1153h)")
    for tag, kw in (("declared", {}), ("no Q1B cap", dict(cap=False)),
                    ("allowance recomputed", dict(second_pass=True)), ("wants fixed", dict(follow=False))):
        r = new.run(10.0, 0.35, 0.83, **kw)
        out.append(f"  {tag:<24} wants {r['wants']:,.0f} out {r['output']:,.0f} ratio {r['ratio']:.3f} binds {r['binds']}")
    out.append("")
    out.append("m x k at F=10 (1153h ratio; 883h in brackets)")
    for m in MS:
        out.append("  m=%-4g " % m + "  ".join(f"k={k:<4g} {new.run(10.0,m,k)['ratio']:.3f} ({old.run(10.0,m,k)['ratio']:.3f})" for k in KS))
    out.append("")
    out.append("FULL GRID (100 cells x 2)")
    out.append(table(old, new))
    return "\n".join(out)


def tests():
    ok = []

    def chk(name, cond, detail=""):
        print(f"[{'ok' if cond else 'FAIL'}] {name} {detail}")
        ok.append(bool(cond))

    old, new = w.World("DE"), w.World("DE1153")
    chk("1 DE1153 uses 1,153 h and 0.85x1380/1153 physical multiplier",
        new.hy == 1153.0 and abs(new.R_phys / new.w0.sum() - 0.85 * 1380 / 1153) < 1e-9)
    chk("2 the 883 h arm still reproduces the 2026-12-05 headline 0.872 (old code path unchanged)",
        abs(old.run(10.0, 0.35, 0.83)["ratio"] - 0.872) < 0.001, f"{old.run(10.0,0.35,0.83)['ratio']:.4f}")
    r = new.run(10.0, 0.35, 0.83)
    chk("3 request's hand figure: 1153h ratio near 0.67 and cap binds",
        0.64 < r["ratio"] < 0.70 and r["capped"], f"ratio {r['ratio']:.4f} capped {r['capped']}")
    chk("4 cap arithmetic: output = 1,202 x N / hours-per-unit at top fifth (+-1%)",
        abs(r["output"] - w.Q1B_UPPER_H * new.n / (new.hy * new.hq[4])) / r["output"] < 0.01,
        f"{r['output']:,.0f} vs {w.Q1B_UPPER_H*new.n/(new.hy*new.hq[4]):,.0f}")
    c = new.run(10.0, 0.0, 0.0, follow=False)
    chk("5 controls: wants fixed, m=0,k=0 -> neither ceiling bites (ratio 1.000)", c["ratio"] > 0.999, f"{c['ratio']:.3f}")
    nc = new.run(10.0, 0.35, 0.83, cap=False)
    chk("6 uncapped output >= capped", nc["output"] >= r["output"] - 1e-9)
    chk("7 higher hours per unit never raises the ratio at the declared cell (1153h <= 883h)",
        r["ratio"] <= old.run(10.0, 0.35, 0.83)["ratio"] + 1e-9)
    chk("8 output <= wants in every cell of a 12-cell sample",
        all(new.run(F, m, k)["output"] <= new.run(F, m, k)["wants"] + 1e-6 for F in (2.0, 10.0) for m in (0.0, 0.35) for k in (0.0, 0.5, 1.0)))
    print("ALL PASS" if all(ok) else "SOME FAILED")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        sys.exit(tests())
    text = main()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RUN_DE1153.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
