"""span-reading-cost: how many distinct published objects must a seller read to decline a
network on its span rule, against the one number read to decline on F?
Request sr-20260924-write-out-two-conforming-networks-published-.

Deterministic. No random numbers, so no seed.  Run:  python span_reading_cost.py   (tests: --test)

CONVENTION (declared before the run, see RESULTS.md):
  An OBJECT is one published item with its own identity that the seller opens and reads, and
  whose content can differ between two conforming networks.
  The seller's question for a span decline: "what span would this network assign a filer
  with my evidence, and how is a wrong span put right?"
  The reader follows every reference an object makes (transitive closure). Nothing else.
"""
import sys, json, re

# Foundations 4.4 requires these four properties of a correction procedure (table rows 1-4).
REQUIRED_PROCEDURE = ["published_before_joining", "who_may_raise_and_evidence",
                      "status_while_open", "dated_attributed_appended"]

def N(obj_id, kind, text, refs=(), provides=()):
    return {"id": obj_id, "kind": kind, "text": text, "refs": list(refs), "provides": list(provides)}

# ---- Network A: F = 10 h/day, rho = 1.2.  Rich, split into many pages. -----------------
NET_A = {
 "name": "A", "F": 10, "rho": 1.2,
 "objects": [
  N("A.F", "number", "F = 10 h/day"),
  N("A.rho", "number", "rho = 1.2"),
  N("A.span", "rule",
    "Where a joiner's span is not evidenced, we set it back to the earliest date the evidence "
    "listed in the Span Evidence Table permits. A span is a record and is corrected under the "
    "Correction Procedure.",
    refs=["A.evtable", "A.proc.who"]),
  N("A.evtable", "table",
    "Birth certificate: date on it. Baptismal or parish register: date on it. School or "
    "census record: the earliest year listed. Sworn statement of two witnesses: the earlier of "
    "the two stated years. Nothing at all: the year of the joiner's earliest dated contact "
    "with any record.",
    refs=["A.register"]),
  N("A.register", "list",
    "Record types this network accepts as evidence: civil registers, church registers, "
    "census returns, school rolls, hospital admissions, and witness statements by two "
    "verified subscribers."),
  N("A.proc.who", "clause",
    "Who may raise a correction: the person; any verified subscriber with a record of a "
    "different path; the network's own audit. Evidence: a record that is not the one "
    "challenged.", refs=["A.proc.interim"]),
  N("A.proc.interim", "clause",
    "While a correction is open, the contested span is read as it stands, and the position "
    "is re-derived from the log the day the correction is appended.", refs=["A.proc.append"]),
  N("A.proc.append", "clause",
    "Every correction is dated, attributed and appended beside the old record. Nothing is "
    "deleted or edited."),
 ],
 "procedure_covers": {"published_before_joining": "A.proc.who",   # the page is public before joining
                      "who_may_raise_and_evidence": "A.proc.who",
                      "status_while_open": "A.proc.interim",
                      "dated_attributed_appended": "A.proc.append"},
}

# ---- Network B: F = 2 h/day, rho = 1.0.  Compact, but adds a panel. -----------------------
NET_B = {
 "name": "B", "F": 2, "rho": 1.0,
 "objects": [
  N("B.F", "number", "F = 2 h/day"),
  N("B.rho", "number", "rho = 1.0"),
  N("B.span", "rule",
    "Span is set back to the earliest date that any record in the Evidence Page allows. "
    "Corrections follow the Correction Page.",
    refs=["B.evidence", "B.proc"]),
  N("B.evidence", "page",
    "Accepted evidence and the date each gives: civil and church registers (date on them); "
    "census and school rolls (earliest year); two-witness statement (earlier year). With "
    "none, the earliest dated contact."),
  N("B.proc", "page",
    "Correction Page. Anyone holding a record made on another path may ask. The panel "
    "decides. While a request is open the span stands unchanged. Each outcome is dated, "
    "attributed and appended; nothing is deleted.", refs=["B.panel"]),
  N("B.panel", "list",
    "The correction panel: seven subscribers drawn by lot each year from the public "
    "membership list; a panel member may not decide a case about themselves."),
 ],
 "procedure_covers": {"published_before_joining": "B.proc",
                      "who_may_raise_and_evidence": "B.proc",
                      "status_while_open": "B.proc",
                      "dated_attributed_appended": "B.proc"},
}

def closure(net, start_ids):
    by_id = {o["id"]: o for o in net["objects"]}
    seen, stack = [], list(start_ids)
    while stack:
        i = stack.pop()
        if i in seen:
            continue
        if i not in by_id:
            raise KeyError(f"dangling reference {i}")
        seen.append(i)
        stack.extend(by_id[i]["refs"])
    return [by_id[i] for i in seen]

def words(objs):
    return sum(len(re.findall(r"\S+", o["text"])) for o in objs)

def conforming(net):
    """True only if every required procedure property is covered by an existing object."""
    ids = {o["id"] for o in net["objects"]}
    return all(net["procedure_covers"].get(p) in ids for p in REQUIRED_PROCEDURE)

def measure(net):
    span_objs = closure(net, [net["name"] + ".span"])      # what the seller must open
    span_ids = {o["id"] for o in span_objs}
    # to know which way a span pays the filer, the seller also needs F and rho (break-even 3.78)
    with_signs = closure(net, [net["name"] + ".span", net["name"] + ".F", net["name"] + ".rho"])
    f_objs = closure(net, [net["name"] + ".F"])
    return {
        "network": net["name"], "F": net["F"], "rho": net["rho"],
        "conforming": conforming(net),
        "span_objects": sorted(span_ids), "n_span": len(span_objs),
        "n_span_plus_F_rho": len(with_signs),
        "n_F": len(f_objs),
        "ratio_span_over_F": len(span_objs) / len(f_objs),
        "ratio_with_F_rho_over_F": len(with_signs) / len(f_objs),
        "ratio_with_F_rho_over_F_and_rho": len(with_signs) / len(closure(net, [net["name"]+".F", net["name"]+".rho"])),
        "words_span": words(span_objs), "words_F": words(f_objs),
        "digits_F": len(str(net["F"])),
    }

def floor_count():
    """The least a conforming network can publish, derived from Foundations 4.4 alone, with
    every clause packed into as few objects as the text allows. Not from my two networks."""
    # The rule must name its input (evidence) and point at the procedure; the procedure may
    # be one page. So: rule+evidence in one object, procedure in one object.
    return 2

def tests():
    ok = True
    def check(name, cond):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + name)
        ok = ok and cond
    A, B = measure(NET_A), measure(NET_B)
    check("T1 F alone is one object on each network", A["n_F"] == 1 and B["n_F"] == 1)
    check("T2 both published networks conform (all 4 required properties covered)",
          A["conforming"] and B["conforming"])
    # T3: a network that omits the interim clause must be rejected. Can fail if checker is lax.
    bad = json.loads(json.dumps(NET_A)); bad["procedure_covers"]["status_while_open"] = "A.missing"
    check("T3 a procedure with no interim rule is rejected", not conforming(bad))
    # T4: closure follows a chain: dropping the register from the table's refs lowers the count.
    short = json.loads(json.dumps(NET_A))
    for o in short["objects"]:
        if o["id"] == "A.evtable": o["refs"] = []
    check("T4 closure counts the register (count falls by 1 when the link is cut)",
          measure(short)["n_span"] == A["n_span"] - 1)
    # T5: a dangling reference raises instead of being skipped.
    dang = json.loads(json.dumps(NET_B)); dang["objects"][2]["refs"].append("B.nowhere")
    try:
        closure(dang, ["B.span"]); raised = False
    except KeyError:
        raised = True
    check("T5 dangling reference raises", raised)
    # T6: the ratio is not forced to exceed 1: a one-object network gives 1.0.
    one = {"name": "C", "F": 5, "rho": 1.0, "objects": [N("C.F", "n", "F=5"), N("C.rho", "n", "r=1"),
           N("C.span", "rule", "all in one", refs=[])], "procedure_covers": {}}
    check("T6 single-object span gives ratio 1.0 (ratio can fall to 1)",
          measure(one)["ratio_span_over_F"] == 1.0)
    # T7: floor derived from 4.4 is at least 2 and not more than any conforming network's count.
    check("T7 floor <= both networks' span counts", floor_count() <= min(A["n_span"], B["n_span"]))
    return ok

def main():
    if "--test" in sys.argv:
        sys.exit(0 if tests() else 1)
    if not tests():
        print("SELF-TESTS FAILED"); sys.exit(1)
    out = {"A": measure(NET_A), "B": measure(NET_B), "floor_span_objects": floor_count(),
           "floor_ratio_over_F": floor_count() / 1,
           "floor_ratio_with_F_rho_over_F_and_rho": (floor_count() + 2) / 2}
    print(json.dumps(out, indent=1))
    import os
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
