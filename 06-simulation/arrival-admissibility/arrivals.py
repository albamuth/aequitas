"""Do arrivals cluster? Day-resolution test on the outreach seat's own record.

Request sr-20261017-from-the-launcher-s-own-run-records-the-same asked for the fraction of run
boundaries whose overlap interval holds no arrival, plus a correlation of inside/outside counts.
The records hold NO arrival time finer than a calendar day (checked: no clock time in
07-outreach/log/runs/, none in index.yaml). So the asked-for rate cannot be observed. This script
does what the records allow:
  1. arrivals = dated `kind: objection` entries in index.yaml (one per filed objection), per UTC day;
  2. clustering tests at day resolution: dispersion index vs a Poisson null, lag-1 autocorrelation;
  3. a MODEL-based admissibility figure (Poisson and negative-binomial), for overlap lengths that the
     caller supplies. That figure is conditional on the supplied length and is NOT an observation.
Run: python -I 06-simulation/arrival-admissibility/arrivals.py [seed]
"""
import os, re, sys, random, math
from collections import Counter
from datetime import date, timedelta

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
INDEX = os.path.join(ROOT, "07-outreach", "memory", "index.yaml")
RUNS = os.path.join(ROOT, "07-outreach", "log", "runs")
RUNPAT = re.compile(r"^run-(\d{4}-\d\d-\d\d)_(\d{6})\.txt$")


def parse_objections(text):
    """Return list of (id, date) for entries with kind: objection. Indentation-based, no yaml lib."""
    out = []
    cur = None
    for line in text.splitlines():
        m = re.match(r"^  (obj-[\w-]+):\s*$", line)
        if m:
            cur = {"id": m.group(1), "kind": None, "date": None}
            out.append(cur)
            continue
        if cur is None:
            continue
        if re.match(r"^\S", line) or re.match(r"^  \S", line):  # left the entry
            cur = None
            continue
        m = re.match(r"^    kind:\s*(\S+)", line)
        if m:
            cur["kind"] = m.group(1)
        m = re.match(r"^    date:\s*'?(\d{4}-\d\d-\d\d)'?", line)
        if m:
            cur["date"] = m.group(1)
    return [(o["id"], o["date"]) for o in out if o["kind"] == "objection" and o["date"]]


def daily_counts(dates, d0, d1):
    c = Counter(dates)
    n = (d1 - d0).days + 1
    return [c.get((d0 + timedelta(days=i)).isoformat(), 0) for i in range(n)]


def dispersion(x):
    m = sum(x) / len(x)
    v = sum((a - m) ** 2 for a in x) / (len(x) - 1)
    return v / m if m > 0 else float("nan")


def lag1(x):
    m = sum(x) / len(x)
    num = sum((x[i] - m) * (x[i + 1] - m) for i in range(len(x) - 1))
    den = sum((a - m) ** 2 for a in x)
    return num / den if den else float("nan")


def poisson(rng, lam):
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= rng.random()
        if p <= L:
            return k
        k += 1


def null_stats(n, lam, reps, rng):
    ds, ls = [], []
    for _ in range(reps):
        x = [poisson(rng, lam) for _ in range(n)]
        if sum(x) == 0:
            continue
        ds.append(dispersion(x))
        ls.append(lag1(x))
    return sorted(ds), sorted(ls)


def pct(sorted_list, q):
    return sorted_list[min(len(sorted_list) - 1, int(q * len(sorted_list)))]


def p_empty_poisson(lam_day, minutes):
    return math.exp(-lam_day * minutes / 1440.0)


def p_empty_negbin(lam_day, disp, minutes):
    """Counts over a window of w days ~ NB with mean lam*w and variance-to-mean ratio disp (>1).
    Day-level dispersion is applied to the window as a stated assumption (it is NOT measured at
    minute scale). P(0) = (1 + mu/r)^(-r), r = mu/(disp-1)."""
    if disp <= 1:
        return p_empty_poisson(lam_day, minutes)
    mu = lam_day  # per day
    r = mu / (disp - 1)
    w = minutes / 1440.0
    return (1 + mu * w / r) ** (-r)


def run_boundaries():
    names = sorted(f for f in os.listdir(RUNS) if RUNPAT.match(f))
    return names


def selftest():
    sample = ("version: 1\nobjections:\n  obj-a:\n    kind: objection\n    date: '2026-01-02'\n    who: x\n"
              "  rul-b:\n    kind: ruling\n    date: '2026-01-03'\n  obj-c:\n    kind: objection\n    date: '2026-01-02'\n")
    assert parse_objections(sample) == [("obj-a", "2026-01-02"), ("obj-c", "2026-01-02")], parse_objections(sample)
    assert daily_counts(["2026-01-02", "2026-01-02"], date(2026, 1, 1), date(2026, 1, 3)) == [0, 2, 0]
    # constant series: dispersion 0; strongly bursty series: dispersion far above 1
    assert dispersion([3, 3, 3, 3]) == 0
    assert dispersion([0, 0, 0, 12, 0, 0, 0, 12]) > 5
    # lag-1 of alternating series is negative, of a ramp positive
    assert lag1([0, 5, 0, 5, 0, 5]) < -0.5 and lag1([1, 2, 3, 4, 5, 6]) > 0.3
    # Poisson null on its own generator sits near 1 (can fail if the generator is broken)
    rng = random.Random(1)
    x = [poisson(rng, 2.0) for _ in range(20000)]
    assert 0.9 < dispersion(x) < 1.1
    # a clustered series must be called clustered by the same test: dispersion above null 97.5th pct
    ds, _ = null_stats(100, 1.0, 400, random.Random(2))
    assert dispersion([0] * 90 + [10] * 10) > pct(ds, 0.975)
    assert abs(p_empty_poisson(1.0, 1440) - math.exp(-1)) < 1e-12
    assert p_empty_negbin(1.0, 3.0, 60) > p_empty_poisson(1.0, 60)  # clustering raises P(empty)
    print("selftests ok")


def main(seed):
    selftest()
    rng = random.Random(seed)
    objs = parse_objections(open(INDEX, encoding="utf-8").read())
    runs = run_boundaries()
    first = date.fromisoformat(RUNPAT.match(runs[0]).group(1))
    last = date.fromisoformat(RUNPAT.match(runs[-1]).group(1))
    dates = [d for _, d in objs if first.isoformat() <= d <= last.isoformat()]
    x = daily_counts(dates, first, last)
    n, tot = len(x), sum(x)
    lam = tot / n
    print(f"run transcripts: {len(runs)} ({first}..{last}); boundaries: {len(runs) - 1}")
    print(f"objection entries in window: {tot} over {n} days; mean {lam:.3f}/day; days with 0: {x.count(0)}; max/day {max(x)}")
    D, R = dispersion(x), lag1(x)
    ds, ls = null_stats(n, lam, 4000, rng)
    pD = sum(1 for d in ds if d >= D) / len(ds)
    print(f"dispersion index {D:.3f}; Poisson null median {pct(ds, .5):.3f}, 95% band [{pct(ds, .025):.3f}, {pct(ds, .975):.3f}]; P(null >= obs) {pD:.4f}")
    print(f"lag-1 autocorr {R:+.3f}; Poisson null 95% band [{pct(ls, .025):+.3f}, {pct(ls, .975):+.3f}]")
    # weekly structure check: Poisson null cannot absorb a weekday effect, so report it
    by_wd = [0] * 7
    for i, v in enumerate(x):
        by_wd[(first + timedelta(days=i)).weekday()] += v
    print("arrivals by weekday Mon..Sun:", by_wd)
    print("model P(overlap holds no arrival) for assumed overlap length L (conditional on L; not observed):")
    for L in (10, 60, 360, 1440):
        print(f"  L={L:5d} min  Poisson {p_empty_poisson(lam, L):.3f}   NegBin(day-dispersion {D:.2f}) {p_empty_negbin(lam, D, L):.3f}")
    # same day-count dispersion on boundary days vs non-boundary days is vacuous: every day has one boundary.
    print("every calendar day contains exactly one nightly boundary, so 'boundary day vs other day' has no contrast.")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20261130)
