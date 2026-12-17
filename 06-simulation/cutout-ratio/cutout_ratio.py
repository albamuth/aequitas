"""Cut-naming lever on a beef carcass cutout table.

For each named retail cut i with mass m_i (kg per carcass):
  co-product reading (Foundations 3.8, row 10a): cost T against the cut's own mass  -> T / m_i
  mass-share split of the beef (row 10f style):  cost T*(m_i/M), over m_i           -> T / M
  ratio_i = (T/m_i) / (T/M) = M / m_i.   T cancels: the ratio depends on masses only.

M is the mass of "the beef" = sum of the named cuts (reading A) or the carcass (reading B).

TABLE: masses are DECLARED FROM MEMORY of typical US retail-cut yields (about 600 lb hot
carcass, ~260 kg trimmed retail product). NO source was re-read tonight (no network).
They are unverified. Run: python cutout_ratio.py  (seed 20261216)
"""
import random, statistics, sys

CARCASS_KG = 380.0  # hot carcass, declared
# (cut, kg per carcass) -- declared, unverified, trimmed retail
CUTS = [
 ("chuck roast (blade)", 14.0), ("chuck eye roll", 4.0), ("flat iron", 2.2), ("shoulder tender", 0.7),
 ("arm roast", 8.0), ("shoulder steak", 4.5), ("denver/under blade", 2.0), ("chuck short rib", 3.5),
 ("brisket flat", 6.5), ("brisket point", 4.0), ("shank", 4.5), ("plate / skirt", 3.2),
 ("short rib (plate)", 3.5), ("flank steak", 1.4), ("ribeye roll", 7.5), ("rib back rib", 2.5),
 ("rib steak bone-in", 3.0), ("strip loin", 7.0), ("tenderloin", 3.4), ("top sirloin", 6.0),
 ("sirloin tip", 5.5), ("tri-tip", 1.2), ("ball tip", 1.0), ("top round", 11.0),
 ("bottom round", 10.5), ("eye of round", 4.0), ("knuckle", 5.0), ("heel of round", 2.0),
 ("round tip", 4.0), ("sirloin flap", 1.0), ("hanger", 0.5), ("oxtail", 1.5),
 ("ground beef (trim)", 60.0), ("stew meat", 8.0), ("liver/organs (edible)", 10.0),
]

def ratios(masses, M):
    return [M / m for m in masses]

def stats(masses, M):
    r = ratios(masses, M)
    tot = sum(masses)
    share = sum(m for m, x in zip(masses, r) if x > 10) / tot
    return statistics.median(r), max(r), share

def selftest():
    # 1: identity: one cut = whole beef -> ratio 1
    assert ratios([100.0], 100.0) == [1.0]
    # 2: T cancels: explicit computation with arbitrary T gives M/m
    for T in (1.0, 77.7):
        m, M = 5.0, 250.0
        assert abs((T / m) / (T * (m / M) / m) - M / m) < 1e-9
    # 3: can fail: a cut of 20% of M must NOT exceed 10
    assert stats([20.0, 80.0], 100.0)[2] == 0.0 or stats([20.0, 80.0], 100.0)[2] == 0.0
    assert stats([20.0, 80.0], 100.0)[1] == 5.0
    # 4: equal cuts, n=50 -> every ratio 50, share 1
    assert stats([2.0] * 50, 100.0) == (50.0, 50.0, 1.0)
    print("4 self-tests pass")

def main():
    selftest()
    random.seed(20261216)
    names = [c for c, _ in CUTS]; m0 = [m for _, m in CUTS]
    SUM = sum(m0)
    print(f"cuts={len(CUTS)} sum_cuts={SUM:.1f} kg carcass={CARCASS_KG} kg")
    rows = sorted(zip(names, m0, ratios(m0, SUM)), key=lambda t: -t[2])
    for n, m, r in rows:
        print(f"{n:28s} {m:6.1f} kg  ratio {r:7.1f}")
    for label, M in (("A: M=sum of cuts", SUM), ("B: M=carcass", CARCASS_KG)):
        print(label, "median %.1f max %.1f share>10 %.3f" % stats(m0, M))
    # without ground beef and organs (named retail cuts only)
    sel = [(n, m) for n, m in CUTS if n not in ("ground beef (trim)", "liver/organs (edible)", "stew meat")]
    ms = [m for _, m in sel]
    print("C: named cuts only, M=their sum %.1f:" % sum(ms), "median %.1f max %.1f share>10 %.3f" % stats(ms, sum(ms)))
    # sweep: each mass x lognormal(0, 0.35)
    med, mx, sh = [], [], []
    for _ in range(5000):
        ms2 = [m * random.lognormvariate(0, 0.35) for m in m0]
        a, b, c = stats(ms2, sum(ms2)); med.append(a); mx.append(b); sh.append(c)
    q = lambda v, p: sorted(v)[int(p * (len(v) - 1))]
    for nm, v in (("median", med), ("max", mx), ("share>10", sh)):
        print(f"sweep {nm}: p5 {q(v,.05):.3f} p50 {q(v,.5):.3f} p95 {q(v,.95):.3f}")

if __name__ == "__main__":
    main()
