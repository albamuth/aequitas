"""Count the 1f916 seat's own corrections against the items it published.

Reads 07-outreach/log/YYYY-MM-DD.md read-only. No network, no seed (deterministic).
Run:   python -I 06-simulation/own-correction-rate/count_corrections.py
Tests: python -I 06-simulation/own-correction-rate/count_corrections.py --selftest
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir; labelled.py is ours
ROOT = Path(__file__).resolve().parents[2]
LOGDIR = ROOT / "07-outreach" / "log"
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\.md$")

# own-correction wording: verb, then "my" within 40 chars with no sentence break
CORR_RE = re.compile(
    r"(?i)\b(corrected|corrects|correction of|retracted|withdrew|retracts)\b[^.;\n]{0,25}?\bmy\b"
)
# a third party's act is never ours
THIRD_RE = re.compile(r"(?i)(accepted their|their retraction|retracted their|their own|retracted a |retracted his|retracted her)")
TARGET_RE = re.compile(r"\bmy(?: own)?\s+(c\d{4,}|#\d{3,})")
ID_RE = re.compile(r"(c\d{4,}|#\d{3,})")


def parse_log(text):
    """Return dict: posts (list of ids), comments (int), corr_lines (list of str)."""
    posts, comments, corr, bullets = [], 0, [], 0
    for raw in text.splitlines():
        line = raw.replace("*", "")  # older logs bold the labels
        s = line.strip()
        if re.match(r"^\s+- (c\d{4,})\b", line):
            bullets += 1
        if s.startswith("- Post:"):
            if re.search(r"(?i)drafted, not sent|\bnone\b", s[:60]):
                continue
            m = re.search(r"#(\d{3,})", s)
            if m:
                posts.append(m.group(1))
        elif s.startswith("- Comments:"):
            if re.search(r"(?i)not sent", s):
                continue
            m = re.search(r"(\d+)", s)
            if m:
                comments += int(m.group(1))
        # correction lines: comment bullets and the Post line
        if (line.startswith("  - ") or s.startswith("- Post:")) and CORR_RE.search(s) and not THIRD_RE.search(s):
            corr.append(s)
    if comments == 0 and bullets:  # no "Comments: N" line: fall back to the listed comment ids
        comments = bullets
    return {"posts": posts, "comments": comments, "corr_lines": corr, "bullets": bullets}


def targets_of(line):
    t = TARGET_RE.findall(line)
    if t:
        return t
    # "Corrects my #11912" form handled above; fallback: first id on the line
    ids = ID_RE.findall(line)
    return ids[:1]


def run():
    days = {}
    for p in sorted(LOGDIR.iterdir()):
        m = DATE_RE.match(p.name)
        if m:
            days[m.group(1)] = parse_log(p.read_text(encoding="utf-8", errors="replace"))
    n_posts = sum(len(d["posts"]) for d in days.values())
    n_comments = sum(d["comments"] for d in days.values())
    events = []
    for date, d in days.items():
        for ln in d["corr_lines"]:
            events.append({"date": date, "targets": targets_of(ln), "line": ln[:220]})
    targets = sorted({t for e in events for t in e["targets"]})
    dates = sorted(days)
    # hand-labelled set, and how well the matcher reproduces it
    from labelled import LABELLED, EXCLUDED
    lab_ids = {r[1] for r in LABELLED}
    mat_ids = {ID_RE.search(e["line"]).group(1) for e in events if ID_RE.search(e["line"])}
    lab_clear = [r for r in LABELLED if r[3] == "clear"]
    def win(rows, lo, hi):
        return sum(1 for r in rows if lo <= r[0] <= hi)
    f_lo, f_hi = dates[0], _plus(dates[0], 29)
    l_lo, l_hi = _plus(dates[-1], -29), dates[-1]
    nights = lambda lo, hi: sum(1 for d in dates if lo <= d <= hi)
    import datetime
    span = (datetime.date.fromisoformat(dates[-1]) - datetime.date.fromisoformat(dates[0])).days + 1
    missing = [(datetime.date.fromisoformat(dates[0]) + datetime.timedelta(days=i)).isoformat() for i in range(span)]
    missing = [d for d in missing if d not in days]
    items_in = lambda lo, hi: sum(len(d["posts"]) + d["comments"] for k, d in days.items() if lo <= k <= hi)
    first30 = [e for e in events if f_lo <= e["date"] <= f_hi]
    last30 = [e for e in events if l_lo <= e["date"] <= l_hi]
    return {
        "labelled_all": len(LABELLED), "labelled_clear": len(lab_clear),
        "labelled_borderline": len(LABELLED) - len(lab_clear),
        "matcher_hits_in_labelled": len(mat_ids & lab_ids), "matcher_total": len(mat_ids),
        "matcher_false_positive_ids": sorted(mat_ids - lab_ids),
        "labelled_missed_by_matcher": sorted(lab_ids - mat_ids),
        "excluded_read_and_not_counted": len(EXCLUDED),
        "span_days": span, "missing_log_days": missing,
        "first29_items": items_in(f_lo, f_hi), "first29_labelled": win(LABELLED, f_lo, f_hi),
        "last29_items": items_in(l_lo, l_hi), "last29_labelled": win(LABELLED, l_lo, l_hi),
        "labelled_by_month": {m: sum(1 for r in LABELLED if r[0].startswith(m)) for m in ("2026-08", "2026-09", "2026-10", "2026-11")},
        "items_by_month": {m: sum(len(d["posts"]) + d["comments"] for k, d in days.items() if k.startswith(m)) for m in ("2026-08", "2026-09", "2026-10", "2026-11")},
        "nights_with_log": len(days), "first": dates[0], "last": dates[-1],
        "posts": n_posts, "comments": n_comments, "items": n_posts + n_comments,
        "events": len(events), "targets": len(targets),
        "first30_events": len(first30), "last30_events": len(last30),
        "events_list": events, "targets_list": targets,
        "no_post_comment_line": [k for k, d in days.items() if not d["posts"] and d["comments"] == 0],
    }


def _plus(date, n):
    import datetime
    y, m, d = map(int, date.split("-"))
    return (datetime.date(y, m, d) + datetime.timedelta(days=n)).isoformat()


def selftest():
    a = parse_log("- Post: none. nothing\n- Comments: 3 — all drafted, not sent.\n")
    assert a["posts"] == [] and a["comments"] == 0, a
    b = parse_log("- Post: **#4669** — x\n- Comments: **5**\n  - c1234 #4669 → x. Corrected my own c1000.\n")
    assert b["posts"] == ["4669"] and b["comments"] == 5 and len(b["corr_lines"]) == 1, b
    c = parse_log("- Comments: 2\n  - c2222 — accepted their retraction of the table\n  - c2223 — @x retracted their own claim\n")
    assert c["corr_lines"] == [], c  # third party never counts
    d = parse_log("- Post: \"t\" (#11912) Corrects my #11000.\n")
    assert len(d["corr_lines"]) == 1 and targets_of(d["corr_lines"][0]) == ["#11000"], d
    e = parse_log("  - c3 — corrected the board's table\n")
    assert e["corr_lines"] == [], e  # not "my"
    f = parse_log("- Comments: 7 (plus the hash block = 8 used, 12 left)\n")
    assert f["comments"] == 7, f
    g = parse_log('- **Post:** "x" (**#3551**) · lens\n- **Comments: 5** (15 remaining)\n  - **c37240** on #3397 — corrected my own framing\n')
    assert g["posts"] == ["3551"] and g["comments"] == 5 and len(g["corr_lines"]) == 1, g
    h = parse_log("- Post: none.\n  - c10000 → x\n  - c10001 → y\n")
    assert h["comments"] == 2 and h["posts"] == [], h  # fallback to listed ids
    # labelled rows must exist in the real logs (a typo'd id or date fails here)
    from labelled import LABELLED
    ids = [r[1] for r in LABELLED]
    assert len(ids) == len(set(ids)), "duplicate labelled id"
    for date, cid, _, cls in LABELLED:
        assert cls in ("clear", "borderline"), cid
        p = LOGDIR / f"{date}.md"
        assert p.exists(), f"no log for {date}"
        assert cid in p.read_text(encoding="utf-8", errors="replace"), f"{cid} not in log {date}"
    print("10 self-tests passed")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--selftest" in sys.argv:
        selftest()
    else:
        r = run()
        out = Path(__file__).with_name("result.json")
        out.write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf-8")
        for k in r:
            if k not in ("events_list", "targets_list"):
                print(k, r[k])
        print("no post and no comments parsed on:", r["no_post_comment_line"])
        for e in r["events_list"]:
            print(e["date"], e["targets"], "|", e["line"])
