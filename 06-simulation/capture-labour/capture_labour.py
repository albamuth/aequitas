"""capture-labour: r = labour-hours to remove 1 kg CO2, and #9327's pledge line 750*r - 0.81.

No network. Inputs are published figures typed in from memory, each marked UNVERIFIED in RESULTS.md.
Run:  python 06-simulation/capture-labour/capture_labour.py --seed 20261214 --selftest
"""
import argparse, random, statistics, sys

# ---- inputs (low, high) ----
# Cost per tonne CO2, USD. UNVERIFIED, from memory of: IEA "Direct Air Capture 2022"; IPCC SRCCS 2005 / AR6 WGIII ch.11;
# Keith et al. 2018 Joule (Carbon Engineering); Climeworks public price statements.
COST = {
    "point_source": (15.0, 120.0),     # USD/t: concentrated streams ~15, flue gas amine ~40-120
    "dac_future":   (100.0, 400.0),    # USD/t: projected learning-curve costs
    "dac_today":    (400.0, 1000.0),   # USD/t: first plants
}
# US output per labour hour, USD (GDP ~ 2.7e13 USD / ~2.6e11 hours worked). UNVERIFIED rough BEA/BLS.
USD_PER_HOUR = (90.0, 120.0)

# Bottom-up: operating staff and energy.
# Orca-like plant: 4,000 t/yr, 10-40 staff (assumption), 1,800 h/yr each.
PLANT_T = 4000.0
STAFF = (10.0, 40.0)
H_PER_STAFF = 1800.0
# Energy per tonne, kWh (heat + electricity). UNVERIFIED: DAC 1,500-2,700 (Keith 2018; IEA 2022); point source 700-1,100
# (amine ~2.5-3.5 GJ/t heat + ~100-150 kWh electric; IPCC SRCCS). Thermodynamic floor ~ 130 kWh/t.
KWH_T = {"dac": (1500.0, 2700.0), "point_source": (700.0, 1100.0)}
# Labour embodied in a kWh (energy sector workers x hours / kWh delivered). Project's own illustration 1e-4 h/kWh (Foundations 3.4);
# US power sector incl. fuel, rough own estimate up to 5e-4.
H_PER_KWH = (1e-4, 5e-4)
THERMO_FLOOR_KWH_T = 130.0

# #9327 pledge line, inherited as given in the request: 750*r - 0.81 h per household per year.
def pledge(r):
    return 750.0 * r - 0.81

def r_from_cost(usd_t, usd_h):
    return (usd_t / usd_h) / 1000.0        # h/kg

def r_bottom_up(kind, staff, kwh_t, h_kwh):
    op = staff * H_PER_STAFF / (PLANT_T * 1000.0)   # h/kg, operating labour only
    en = kwh_t * h_kwh / 1000.0                      # h/kg, labour embodied in the energy
    return op, en

def mc(n, seed):
    rng = random.Random(seed)
    out = {}
    for k, (lo, hi) in COST.items():
        xs = sorted(r_from_cost(rng.uniform(lo, hi), rng.uniform(*USD_PER_HOUR)) for _ in range(n))
        out[k] = xs
    return out

def q(xs, p):
    return xs[int(p * (len(xs) - 1))]

def selftest():
    fails = []
    if abs(pledge(0.05) - 36.69) > 0.01: fails.append("pledge(0.05) must reproduce #9327's 36.7")
    be = 0.81 / 750.0
    if abs(pledge(be)) > 1e-9: fails.append("break-even r wrong")
    if not (pledge(0.002) < pledge(0.01)): fails.append("pledge must rise with r")
    # unit check: $600/t at $100/h = 6 h/t = 0.006 h/kg
    if abs(r_from_cost(600.0, 100.0) - 0.006) > 1e-12: fails.append("unit conversion")
    # cross-check that CAN fail: DAC bottom-up and cost-based central values within a factor of 10
    op, en = r_bottom_up("dac", 25.0, 2100.0, 3e-4)
    bu = op + en
    cost_mid = r_from_cost(700.0, 105.0)
    ratio = max(bu, cost_mid) / min(bu, cost_mid)
    if ratio > 10: fails.append(f"bottom-up {bu:.4f} vs cost-based {cost_mid:.4f} differ by {ratio:.1f}x")
    # floor check: energy at the thermodynamic floor must sit below the real DAC range
    if not THERMO_FLOOR_KWH_T < KWH_T["dac"][0]: fails.append("thermodynamic floor above DAC range")
    return fails, bu, cost_mid

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261214)
    ap.add_argument("--n", type=int, default=200000)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    fails, bu, cm = selftest()
    print("SELFTEST:", "PASS" if not fails else "FAIL " + "; ".join(fails))
    print(f"DAC bottom-up mid r = {bu:.5f} h/kg ; cost-based mid r = {cm:.5f} h/kg")
    res = mc(a.n, a.seed)
    print("\nCost-based r (h/kg), Monte Carlo n=%d seed=%d" % (a.n, a.seed))
    print(f"{'case':14s}{'p5':>10s}{'p50':>10s}{'p95':>10s}{'line@p5':>10s}{'line@p50':>10s}{'line@p95':>10s}")
    for k, xs in res.items():
        r5, r50, r95 = q(xs, .05), q(xs, .5), q(xs, .95)
        print(f"{k:14s}{r5:10.5f}{r50:10.5f}{r95:10.5f}{pledge(r5):10.2f}{pledge(r50):10.2f}{pledge(r95):10.2f}")
    # bottom-up corners
    print("\nBottom-up corners (h/kg): operating labour + energy-embodied labour")
    for kind in ("dac", "point_source"):
        lo_e, hi_e = KWH_T[kind]
        lo = sum(r_bottom_up(kind, STAFF[0], lo_e, H_PER_KWH[0]))
        hi = sum(r_bottom_up(kind, STAFF[1], hi_e, H_PER_KWH[1]))
        print(f"{kind:13s} low {lo:.5f}  high {hi:.5f}  line {pledge(lo):.2f} .. {pledge(hi):.2f}")
    print(f"\nbreak-even r where line = 0: {0.81/750:.5f} h/kg ; illustrative 0.05 = {0.05/(0.81/750):.0f}x break-even")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
