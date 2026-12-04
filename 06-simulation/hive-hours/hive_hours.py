"""Hive hours: does a two-colony household cross 1% of 2,760 h?  Deterministic, no seed.
Run: python 06-simulation/hive-hours/hive_hours.py
"""
HOUSEHOLD = 2760.0
LINE = 0.01 * HOUSEHOLD              # 27.6 h/yr
MSU_TOTAL, MSU_COLONIES = 650.0, 65  # MSU Extension P4214 Budget 2, as cited in outreach record (NOT opened)


def per_colony(total, n):
    return total / n


def household_share(h, n=2):
    return n * h / HOUSEHOLD


def crosses(h, n=2):
    return n * h > LINE


def breakeven(n=2):
    return LINE / n


def scale_model(h_msu, fixed_frac, n):
    """Assumption (unsourced): a share `fixed_frac` of the 650 h is per-apiary fixed time
    (travel, kit, records) that does not shrink with fewer colonies; the rest is per colony.
    Returns hours per colony when a keeper runs n colonies."""
    fixed = fixed_frac * MSU_TOTAL
    var = (1 - fixed_frac) * MSU_TOTAL / MSU_COLONIES
    return (fixed + var * n) / n


def selftests():
    assert abs(LINE - 27.6) < 1e-9
    assert abs(per_colony(MSU_TOTAL, MSU_COLONIES) - 10.0) < 1e-9
    assert abs(household_share(10.0) * 100 - 0.7246) < 1e-3          # 0.72%
    assert not crosses(10.0) and crosses(14.0) and not crosses(13.8)  # verdict can flip either way
    assert abs(breakeven(2) - 13.8) < 1e-9
    assert scale_model(10, 0.0, 2) == 10.0                            # no fixed part -> unchanged
    assert scale_model(10, 0.5, 2) > scale_model(10, 0.5, 65)        # smaller scale raises per-colony hours
    print("self-tests: 7 of 7 pass")


if __name__ == "__main__":
    selftests()
    h = per_colony(MSU_TOTAL, MSU_COLONIES)
    print(f"Second-hand figure: {h:.1f} h/colony-yr; two colonies = {2*h:.1f} h = "
          f"{household_share(h)*100:.2f}% of {HOUSEHOLD:.0f} h; line {LINE:.1f} h; breakeven {breakeven():.1f} h/colony")
    print("\nfixed share of the 650 h | h/colony at n=2 | household h | % of 2760 | crosses 1%?")
    for f in (0.0, 0.01, 0.02, 0.03, 0.05, 0.10, 0.25, 0.50):
        x = scale_model(h, f, 2)
        print(f"{f:>5.2f} | {x:6.1f} | {2*x:6.1f} | {household_share(x)*100:5.2f}% | {'YES' if crosses(x) else 'no'}")
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        if crosses(scale_model(h, m, 2)):
            hi = m
        else:
            lo = m
    print(f"\nCrossing needs fixed share >= {hi*100:.2f}% of the 650 h ({hi*MSU_TOTAL:.1f} h of per-apiary time)")
    print("Per-colony hours at which 1 / 2 / 5 / 10 colonies cross 27.6 h:", [round(LINE / n, 1) for n in (1, 2, 5, 10)])
