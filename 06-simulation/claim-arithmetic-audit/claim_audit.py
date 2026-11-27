#!/usr/bin/env python3
"""Claim-arithmetic audit over the five core documents.

Two mechanical passes (no randomness, no seed):
  A. EQUATIONS: every `expr = result` whose left side is pure numbers and
     operators is evaluated and compared with the printed result.
  B. CONCLUSIONS: every sentence that opens with a marker word (CONVENTION
     below) and sits within WINDOW lines after a table row or an equation is
     counted. Its numbers are looked up in that window ("grounded").
     An ungrounded number is NOT a verdict; it goes to a manual-review list.

Usage: python claim_audit.py [--out DIR]
"""
import ast, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOCS = ["Foundations", "Overview", "Objections", "Conformance", "Strategy"]
WINDOW = 14  # lines back from the conclusion line

# ---- the published enumeration convention (also printed into RESULTS.md) ----
MARKERS = [r"In plain words", r"So\b", r"Therefore\b", r"Thus\b", r"Hence\b",
           r"It follows\b", r"This shows\b", r"This means\b", r"The result\b"]
MARK_RE = re.compile(r"(?:^|(?<=[.!?:]\s)|(?<=:\s))(?:" + "|".join(MARKERS) + r")")
UNITS = r"(?:h|kg|MJ|t|ha|kWh|TWh|min|hours?|hrs?|days?|years?|yr|units?|g|km|litres?)"
NUM = r"\d[\d,]*(?:\.\d+)?"
OPS = r"(?:[×÷*/+−·x]|\s-\s)"


def clean(s):
    s = s.replace("**", "").replace("`", "").replace("\\*", "*")
    s = s.replace("−", "-").replace(" ", " ").replace(" ", " ")
    return s


def num(s):
    return float(s.replace(",", ""))


def safe_eval(expr):
    node = ast.parse(expr, mode="eval")
    for n in ast.walk(node):
        if not isinstance(n, (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant,
                              ast.Add, ast.Sub, ast.Mult, ast.Div, ast.USub, ast.UAdd)):
            raise ValueError("unsafe")
    return eval(compile(node, "<e>", "eval"), {"__builtins__": {}}, {})


# LHS: alternating numbers (optionally with unit / parens) and operators
TERM = r"\(?\s*" + NUM + r"(?:\s*%)?(?:\s*" + UNITS + r"\b)?\s*\)?"
LHS = TERM + r"(?:\s*" + OPS + r"\s*" + TERM + r")+"
EQ_RE = re.compile("(" + LHS + r")\s*=\s*([+-]?" + NUM + r")(\s*[%×x]?)")


def to_expr(lhs):
    e = re.sub(r"(?<=\d)\s*%", "/100", lhs)
    e = re.sub(r"(?<=\d)\s*" + UNITS + r"\b", "", e)
    e = e.replace("×", "*").replace("÷", "/").replace("·", "*")
    e = re.sub(r"(?<=[\d)])\s*x\s*(?=[\d(])", "*", e)
    e = e.replace(",", "")
    return e.strip()


def decimals(s):
    s = s.replace(",", "")
    return len(s.split(".")[1]) if "." in s else 0


def check_equation(lhs, rhs_txt, suffix):
    """returns (status, value, stated). status in ok / soft / hard / skip"""
    try:
        val = safe_eval(to_expr(lhs))
    except Exception:
        return "skip", None, None
    stated = num(rhs_txt.lstrip("+"))
    d = decimals(rhs_txt)
    half = 0.5 * 10 ** (-d)
    cands = [val]
    if "%" in suffix:
        cands.append(val * 100)
    # trailing zeros in an integer result may be rounding (e.g. 1,686 vs 1686.4)
    best = min(abs(c - stated) for c in cands)
    if best <= half * 1.0001:
        return "ok", val, stated
    if d >= 1 and best <= 1.0 * 10 ** (-d) * 1.0001:   # off by one last decimal: truncation
        return "soft", val, stated
    return "hard", val, stated


def split_sentences(line):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z*`(])", line) if s.strip()]


def numbers_in(text):
    out = []
    for m in re.finditer(r"(?<![\w.])(-?" + NUM + r")(?![\w])", text):
        raw = m.group(1)
        try:
            out.append((raw, num(raw)))
        except ValueError:
            pass
    return out


def window_numbers(lines, i):
    vals = []
    for j in range(max(0, i - WINDOW), i + 1):
        for raw, v in numbers_in(lines[j]):
            vals.append(v)
    return vals


def grounded(raw, v, wvals):
    d = decimals(raw)
    tol = 0.5 * 10 ** (-d) * 1.01
    pool = list(wvals)
    for w in wvals:
        pool += [w * 100, w / 100] if 0 < abs(w) < 1000 else []
    return any(abs(v - w) <= max(tol, abs(w) * 0.0051) for w in pool)


def trivial(raw, v):
    return v in (0, 1, 2, 3, 4, 5) or (1900 <= v <= 2100 and "," not in raw) or len(raw) == 1


def analyse(lines):
    eqs, concs = [], []
    for i, ln in enumerate(lines):
        t = clean(ln)
        for m in EQ_RE.finditer(t):
            st, val, stated = check_equation(m.group(1), m.group(2), m.group(3))
            eqs.append(dict(line=i + 1, text=m.group(0).strip(), status=st, value=val, stated=stated))
        # conclusion sentences
        if t.lstrip("> |-*").startswith("|"):
            continue
        has_support = any(lines[j].lstrip("> ").lstrip().startswith("|") or EQ_RE.search(clean(lines[j]))
                          for j in range(max(0, i - WINDOW), i + 1)
                          if not (j == i and not EQ_RE.search(clean(lines[j]))))
        if not has_support:
            continue
        for s in split_sentences(t.lstrip("> ").strip()):
            s2 = s.lstrip("*_ ")
            if MARK_RE.match(s2) and (re.search(r"\d", s2) or True):
                ns = [(r, v) for r, v in numbers_in(s2) if not trivial(r, v)]
                wv = window_numbers([clean(x) for x in lines], i)
                # numbers produced by the sentence itself via `a = b` do not ground themselves
                ungrounded = [r for r, v in ns if not grounded(r, v, [w for w in wv_without_line(lines, i, wv)])]
                concs.append(dict(line=i + 1, text=s2[:300], n_numbers=len(ns), ungrounded=ungrounded,
                                  has_digit=bool(re.search(r"\d", s2))))
    return eqs, concs


def table_followers(lines):
    """Broader class B: the first sentence of the first prose line within 3 lines
    after a table block that holds at least 4 numbers. Numbers in it are looked up
    in that table block (plus the WINDOW lines before it)."""
    out = []
    is_tab = lambda s: s.lstrip("> ").lstrip().startswith("|")
    i = 0
    n = len(lines)
    while i < n:
        if is_tab(lines[i]):
            j = i
            while j < n and is_tab(lines[j]):
                j += 1
            block = [clean(x) for x in lines[i:j]]
            nums = [v for b in block for _, v in numbers_in(b)]
            if len(nums) >= 4:
                k = j
                while k < n and k < j + 3 and (not lines[k].strip() or lines[k].strip() == ">"):
                    k += 1
                if k < n and not is_tab(lines[k]) and lines[k].strip() not in ("", ">") \
                        and not lines[k].lstrip("> ").startswith("#"):
                    s = split_sentences(clean(lines[k]).lstrip("> ").strip())
                    if s:
                        sent = s[0].lstrip("*_ ")
                        wv = [v for x in lines[max(0, i - WINDOW):j] for _, v in numbers_in(clean(x))]
                        ns = [(r, v) for r, v in numbers_in(sent) if not trivial(r, v)]
                        ung = [r for r, v in ns if not grounded(r, v, wv)]
                        out.append(dict(line=k + 1, text=sent[:300], n_numbers=len(ns), ungrounded=ung,
                                        has_digit=bool(re.search(r"\d", sent)), marker=bool(MARK_RE.match(sent))))
            i = j
        else:
            i += 1
    return out


def wv_without_line(lines, i, wv):
    """window numbers from the preceding lines only (not the sentence's own line)."""
    vals = []
    for j in range(max(0, i - WINDOW), i):
        for raw, v in numbers_in(clean(lines[j])):
            vals.append(v)
    return vals


def run(out_dir=None):
    report = {}
    for d in DOCS:
        p = os.path.join(ROOT, "00-strategy", f"Aequitas_{d}.md")
        with open(p, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        eqs, concs = analyse(lines)
        report[d] = dict(equations=eqs, conclusions=concs, followers=table_followers(lines))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "audit.json"), "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=1, ensure_ascii=False)
    return report


def summary(report):
    rows = []
    for d, r in report.items():
        e = r["equations"]
        c = r["conclusions"]
        rows.append((d, len(e), sum(x["status"] == "ok" for x in e), sum(x["status"] == "soft" for x in e),
                     sum(x["status"] == "hard" for x in e), sum(x["status"] == "skip" for x in e),
                     len(c), sum(x["has_digit"] for x in c), sum(bool(x["ungrounded"]) for x in c),
                     len(r["followers"]), sum(x["has_digit"] for x in r["followers"]),
                     sum(bool(x["ungrounded"]) for x in r["followers"])))
    return rows


if __name__ == "__main__":
    out = None
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    rep = run(out)
    print("doc, equations, ok, soft(last digit), hard, skipped, A:conclusions, A:with_digit, A:ungrounded, "
          "B:table_followers, B:with_digit, B:ungrounded")
    tot = [0] * 11
    for row in summary(rep):
        print(*row, sep=", ")
        for k in range(11):
            tot[k] += row[k + 1]
    print("TOTAL", *tot, sep=", ")
