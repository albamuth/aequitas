"""Gaps between outreach-seat runs, from the launcher's run transcripts.

The request asks for first/last AUTHENTICATED API READ per run. No record holds
those (client.py logs nothing per read). So this reports the two times the
records DO hold, as labelled proxies:
  start = run filename stamp (launcher start, local time)
  end   = transcript file mtime (last line the launcher wrote, local time)
Run: python -I 06-simulation/run-record-gaps/run_gaps.py [N]
"""
import os, re, sys, json
from datetime import datetime, timedelta

RUNS = os.path.join(os.path.dirname(__file__), "..", "..", "07-outreach", "log", "runs")
PAT = re.compile(r"^run-(\d{4}-\d\d-\d\d)_(\d{6})\.txt$")


def parse_start(name):
    m = PAT.match(name)
    if not m:
        return None
    return datetime.strptime(m.group(1) + m.group(2), "%Y-%m-%d%H%M%S")


def gaps(runs):
    """runs: list of (start,end) sorted by start. Returns end->next-start gaps."""
    return [runs[i + 1][0] - runs[i][1] for i in range(len(runs) - 1)]


def starts_gaps(runs):
    return [runs[i + 1][0] - runs[i][0] for i in range(len(runs) - 1)]


def load(n=14, runs_dir=RUNS):
    out = []
    for f in sorted(os.listdir(runs_dir)):
        s = parse_start(f)
        if s is None:
            continue
        # filename stamps are UTC; convert mtime to UTC (tz-aware, then drop tz)
        from datetime import timezone
        e = datetime.fromtimestamp(os.path.getmtime(os.path.join(runs_dir, f)), timezone.utc).replace(tzinfo=None)
        out.append((f, s, e))
    return out[-n:]


def fmt(td):
    t = int(td.total_seconds())
    return f"{t // 3600}h{(t % 3600) // 60:02d}m"


def has_read_log(runs_dir=RUNS):
    """True if any transcript carries a per-read timestamp line."""
    rd = re.compile(r"(GET |authenticated).*\d\d:\d\d:\d\d|\d\d:\d\d:\d\d.*(GET |authenticated)", re.I)
    for f in os.listdir(runs_dir):
        with open(os.path.join(runs_dir, f), encoding="utf-8", errors="replace") as fh:
            if any(rd.search(line) for line in fh):
                return True
    return False


def selftest():
    a = datetime(2026, 1, 1, 8, 0, 0)
    r = [(a, a + timedelta(minutes=10)), (a + timedelta(days=1), a + timedelta(days=1, minutes=5)),
         (a + timedelta(days=3), a + timedelta(days=3, minutes=1))]
    g = gaps(r)
    assert g == [timedelta(hours=23, minutes=50), timedelta(days=1, hours=23, minutes=55)], g
    assert starts_gaps(r) == [timedelta(days=1), timedelta(days=2)]
    assert parse_start("run-2026-11-27_080001.txt") == datetime(2026, 11, 27, 8, 0, 1)
    assert parse_start("notarun.txt") is None
    assert fmt(timedelta(hours=25, minutes=3)) == "25h03m"
    print("selftests ok")


if __name__ == "__main__":
    selftest()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    rows = load(n)
    print("per-read timestamps present in any transcript:", has_read_log())
    r = [(s, e) for _, s, e in rows]
    assert all(e >= s for s, e in r), "negative run length: timezone mismatch between filename and mtime"
    for (f, s, e) in rows:
        print(f"{f}  start {s:%m-%d %H:%M:%S}  end(mtime) {e:%m-%d %H:%M:%S}  len {fmt(e - s)}")
    g = gaps(r)
    sg = starts_gaps(r)
    print("end->next-start gaps:", [fmt(x) for x in g])
    print("  max", fmt(max(g)), " min", fmt(min(g)))
    print("start->start gaps:", [fmt(x) for x in sg])
    print("  max", fmt(max(sg)), " min", fmt(min(sg)))
    lens = [e - s for s, e in r]
    print("run length max", fmt(max(lens)), " min", fmt(min(lens)))
