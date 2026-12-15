"""
service_share.py -- what share of the 1,380 h/yr median-adult anchor is labour in
services delivered to the person with no physical good handed over, by category,
and the materials and energy those services consumed.

Extends ../median-lifestyle/health_share.py (same data, same scaling).

PART A  BLS employment-requirements matrix x PCE final demand (domestic hours,
        by PCE category and by the industry the jobs sit in).
PART B  EXIOBASE 3 (2022): for US household demand of five service product groups,
        hours (domestic and foreign), by supplier class; energy (TJ); material
        extraction (kt).  Cached in service_share_partb.json.

Per-capita -> median adult uses the neighbour's factor ANCHOR / TOTAL_PER_CAP.

Run:  python service_share.py [--test] [--no-exio]
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "median-lifestyle"))
import health_share as hs  # noqa: E402  (neighbour; reads data/ in place)

CACHE_B = os.path.join(HERE, "service_share_partb.json")
OUT = os.path.join(HERE, "service_share_result.json")
POP = hs.POP
ANCHOR = hs.ANCHOR
TOTAL_PC = hs.TOTAL_PER_CAP
SCALE = ANCHOR / TOTAL_PC

# ---- PCE categories (1-based), labels from FDSectorPlan2034.xlsx -------------
STRICT = {   # service delivered to the person, nothing physical handed over
    "Healthcare services": ([41, 42, 43, 44, 45], "P85"),
    "Education": ([67, 68, 69], "P80"),
    "Childcare, social services, religious": ([72], "P85"),
    "Personal care and clothing services": ([71], "P93"),
    "Other professional services": ([70], "P93"),
}
BROAD_EXTRA = {   # services too, but not 'delivered to the person' in the strict sense
    "Recreation, clubs, museums, other": ([51, 52, 54], "P92"),
    "Household maintenance": ([73], "P93"),
    "Vehicle repair and services": ([46, 47], None),
    "Transport": ([48, 49, 50], None),
    "Accommodation": ([57], None),
    "Finance and insurance": ([58, 59, 60, 61, 62, 63], None),
    "Telecom, post, internet": ([64, 65, 66], None),
}
# healthcare items that are NOT strict services (a physical good moves, or paperwork)
HEALTH_OTHER = {"Drugs and medical devices": [27, 14], "Health insurance": [62]}

# Lower heating values, MJ/kg, typed constants (IPCC 2006 default NCV, rounded).
# Keyed by the last part of each EXIOBASE 'Fossil Fuels' extraction row name.
HEATING_MJ_PER_KG = {
    "Anthracite": 26.7, "Coking Coal": 28.2, "Other Bituminous Coal": 25.8,
    "Other Sub-Bituminous Coal": 18.9, "Lignite (brown coal)": 11.9, "Peat": 9.8,
    "Crude oil": 42.3, "Oil shale and tar sands": 8.9, "Natural gas": 48.0,
    "Natural gas liquids": 44.2,
}

# EXIOBASE product groups
GROUPS = {
    "P85": ["Health and social work services (85)"],
    "P80": ["Education services (80)"],
    "P93": ["Other services (93)", "Private households with employed persons (95)"],
    "P92": ["Membership organisation services n.e.c. (91)",
            "Recreational, cultural and sporting services (92)"],
}


def all_categories():
    d = {}
    for k, (cats, g) in {**STRICT, **BROAD_EXTRA}.items():
        d[k] = (cats, g)
    return d


# ---- Part A ------------------------------------------------------------------
def part_a():
    a = hs.part_a()
    cats = {}
    for k, (cl, g) in all_categories().items():
        h = sum(a["categories"].get(c, None)["hours"] if c in a["categories"] else 0 for c in cl)
        cats[k] = dict(cats=cl, group=g, dom=h)
    return a, cats


def full_dom_hours():
    """Domestic hours per capita for every PCE category 1..79 (margins left out)."""
    E, FD = hs.load()
    jobs = E @ FD
    hrs = jobs * 1000 * hs.H / POP
    col_h = hrs.sum(axis=0)
    return col_h, hrs


# ---- Part B ------------------------------------------------------------------
def part_b():
    import pymrio
    print("parsing EXIOBASE 3 (~2-4 min)...", flush=True)
    exio = pymrio.parse_exiobase3(path=hs.EXIO_ZIP)
    exio.calc_all()
    A = exio.A.values.astype(np.float64)
    x = exio.x["indout"].values.astype(np.float64)
    idx = exio.A.index
    regions = np.array([r for r, _ in idx])
    products = np.array([p for _, p in idx])
    with np.errstate(divide="ignore", invalid="ignore"):
        inv_x = np.where(x > 0, 1.0 / x, 0.0)

    def intens(F, rows):
        return F.loc[rows].sum(axis=0).values.astype(np.float64) * inv_x

    Fe = exio.employment.F
    hrs_rows = [s for s in Fe.index if str(s).startswith("Employment hours")]
    e_h = intens(Fe, hrs_rows)
    # EXIOBASE 2022 'energy/F.txt' is all zeros (checked: sum of |F| = 0), so energy
    # is read from fossil-fuel extraction x heating value instead (lower bound).
    Fm = exio.material.F
    m_rows = [s for s in Fm.index if str(s).startswith("Domestic Extraction Used")]
    e_mat = intens(Fm, m_rows)
    fossil = [s for s in m_rows if "Fossil Fuels" in s]
    e_fossil = np.zeros_like(e_mat)
    for s in fossil:
        e_fossil += HEATING_MJ_PER_KG[s.split(" - ")[-1]] * intens(Fm, [s])   # kt * MJ/kg
    e_fin = e_gross = e_fossil

    Y = exio.Y
    cols = [c for c in Y.columns if c[0] == "US"
            and c[1] == "Final consumption expenditure by households"]
    y = Y[cols].sum(axis=1).values.astype(np.float64)
    pset = {k: np.isin(products, v) for k, v in GROUPS.items()}
    rhs = [y] + [np.where(m, y, 0.0) for m in pset.values()]
    L = np.eye(A.shape[0]) - A
    xs = np.linalg.solve(L, np.column_stack(rhs))

    # supplier classes
    names = list(dict.fromkeys(products.tolist()))
    i_con = names.index("Construction work (45)")
    cls = np.array(["services"] * len(products), dtype=object)
    pos = {n: i for i, n in enumerate(names)}
    pidx = np.array([pos[p] for p in products])
    cls[pidx < i_con] = "materials_energy"
    cls[pidx == i_con] = "construction"
    cls[pidx == pos["Secondary construction material for treatment, Re-processing of secondary construction material into aggregates"]] = "materials_energy"
    us = regions == "US"

    keys = ["ALL"] + list(GROUPS)
    out = {}
    for j, k in enumerate(keys):
        v = xs[:, j]
        hh = e_h * v
        rec = dict(
            hours_dom=float(hh[us].sum() * 1e6 / POP),
            hours_for=float(hh[~us].sum() * 1e6 / POP),
            energy_final_MJ=float((e_fossil * v).sum() * 1e6 / POP),   # kt x MJ/kg = 1e6 MJ
            energy_gross_MJ=float((e_fossil * v).sum() * 1e6 / POP),
            material_kg=float((e_mat * v).sum() * 1e6 / POP),          # kt -> kg
        )
        for c in ("materials_energy", "construction", "services"):
            m = cls == c
            rec["hours_" + c] = float(hh[m].sum() * 1e6 / POP)
        out[k] = rec
    return dict(parts=out, groups=GROUPS)


# ---- assemble ----------------------------------------------------------------
def assemble(a, b, p93_pooled=False):
    """p93_pooled=True replaces the EXIOBASE 'Other services' foreign ratio (3.0, not
    credible for haircuts and legal work) with the pooled ratio of health, education
    and recreation (about 0.4)."""
    col_h, _ = full_dom_hours()
    margin_h = sum(col_h[c - 1] for c in hs.MARGIN_CATS)  # services get no margin
    cats_out = {}
    for k, (cl, g) in all_categories().items():
        dom = float(sum(col_h[c - 1] for c in cl))
        cats_out[k] = dict(cats=cl, group=g, dom=dom)
    # foreign ratio and intensities per EXIOBASE group
    grp = {}
    if b:
        for g, rec in b["parts"].items():
            if g == "ALL":
                continue
            tot = rec["hours_dom"] + rec["hours_for"]
            grp[g] = dict(
                r_for=rec["hours_for"] / rec["hours_dom"] if rec["hours_dom"] else 0.0,
                frac_mat=rec["hours_materials_energy"] / tot if tot else 0.0,
                mj_fin_per_h=rec["energy_final_MJ"] / tot if tot else 0.0,
                mj_gross_per_h=rec["energy_gross_MJ"] / tot if tot else 0.0,
                kg_per_h=rec["material_kg"] / tot if tot else 0.0,
            )
    whole_r = (b["parts"]["ALL"]["hours_for"] / b["parts"]["ALL"]["hours_dom"]) if b else 0.9
    pooled_r = None
    if b:
        pg = [b["parts"][g] for g in ("P85", "P80", "P92")]
        pooled_r = sum(p["hours_for"] for p in pg) / sum(p["hours_dom"] for p in pg)
    rows = {}
    for k, v in cats_out.items():
        gi = grp.get(v["group"]) if v["group"] else None
        r = gi["r_for"] if gi else whole_r      # no matching product: whole-economy ratio
        if gi and p93_pooled and v["group"] == "P93":
            r = pooled_r
        tot_pc = v["dom"] * (1 + r)
        row = dict(cats=v["cats"], dom_pc=v["dom"], r_for=r, tot_pc=tot_pc,
                   hours_median_adult=tot_pc * SCALE,
                   share=tot_pc * SCALE / ANCHOR)
        if gi:
            row.update(frac_mat=gi["frac_mat"],
                       hours_mat_energy=tot_pc * SCALE * gi["frac_mat"],
                       energy_final_MJ=tot_pc * SCALE * gi["mj_fin_per_h"],
                       energy_gross_MJ=tot_pc * SCALE * gi["mj_gross_per_h"],
                       material_kg=tot_pc * SCALE * gi["kg_per_h"])
        rows[k] = row
    strict = {k: rows[k] for k in STRICT}
    broad = {k: rows[k] for k in BROAD_EXTRA}
    s_h = sum(v["hours_median_adult"] for v in strict.values())
    b_h = sum(v["hours_median_adult"] for v in broad.values())
    def tot(key, rs):
        return sum(v.get(key, 0.0) for v in rs.values())
    # healthcare 218 reproduced from the neighbour
    hs_a = hs.part_a()
    hb = None
    if b:
        hb = dict(health_dom=b["parts"]["P85"]["hours_dom"], health_for=b["parts"]["P85"]["hours_for"],
                  all_dom=b["parts"]["ALL"]["hours_dom"], all_for=b["parts"]["ALL"]["hours_for"])
    h_assembled = hs.assemble(hs_a, hb) if hb else None
    return dict(rows=rows, strict_hours=s_h, strict_share=s_h / ANCHOR,
                broad_extra_hours=b_h, broad_share=(s_h + b_h) / ANCHOR,
                strict_mat_energy_hours=tot("hours_mat_energy", strict),
                strict_energy_final_MJ=tot("energy_final_MJ", strict),
                strict_energy_gross_MJ=tot("energy_gross_MJ", strict),
                strict_material_kg=tot("material_kg", strict),
                groups=grp, health218=h_assembled, whole_r=whole_r,
                health_other=dict(
                    (k, sum(col_h[c - 1] for c in cl)) for k, cl in HEALTH_OTHER.items()),
                margin_h=float(margin_h))


def report(use_exio=True):
    a = hs.part_a()
    if use_exio:
        b = part_b()
        json.dump(b, open(CACHE_B, "w"), indent=1)
    else:
        b = json.load(open(CACHE_B))
    s = assemble(a, b)
    sp = assemble(a, b, p93_pooled=True)
    json.dump(dict(exio_ratio=s, pooled_ratio=sp), open(OUT, "w"), indent=1, default=str)
    W = 96
    print("=" * W)
    print(f"{'category':<42}{'dom h/cap':>10}{'foreign x':>10}{'h/median adult':>16}{'share':>8}")
    for grpname, rs in (("STRICT", {k: s['rows'][k] for k in STRICT}),
                        ("BROAD EXTRA", {k: s['rows'][k] for k in BROAD_EXTRA})):
        print("-" * W, "\n", grpname)
        for k, v in rs.items():
            print(f"  {k:<40}{v['dom_pc']:10.1f}{v['r_for']:10.2f}{v['hours_median_adult']:16.1f}{100*v['share']:7.1f}%")
    print("-" * W)
    print(f"STRICT TOTAL  {s['strict_hours']:.0f} h of {ANCHOR:.0f}  = {100*s['strict_share']:.1f}%")
    print(f"BROAD  TOTAL  {s['strict_hours']+s['broad_extra_hours']:.0f} h = {100*s['broad_share']:.1f}%")
    print(f"strict set, hours in materials+energy supply: {s['strict_mat_energy_hours']:.0f} h "
          f"({100*s['strict_mat_energy_hours']/s['strict_hours']:.1f}% of the set)")
    print(f"strict set, fossil-fuel energy content: {s['strict_energy_gross_MJ']/1000:.1f} GJ per median adult per year")
    print(f"strict set, material extraction: {s['strict_material_kg']:.0f} kg per median adult per year")
    print(f"SENSITIVITY (foreign ratio of 'Other services' set to pooled {sp['rows']['Personal care and clothing services']['r_for']:.2f}):")
    print(f"  STRICT {sp['strict_hours']:.0f} h = {100*sp['strict_share']:.1f}%   BROAD {sp['strict_hours']+sp['broad_extra_hours']:.0f} h = {100*sp['broad_share']:.1f}%")
    for k in ("Personal care and clothing services", "Other professional services"):
        print(f"  {k}: {sp['rows'][k]['hours_median_adult']:.1f} h (vs {s['rows'][k]['hours_median_adult']:.1f})")
    print(f"  strict mat+energy-supply labour {sp['strict_mat_energy_hours']:.0f} h; fossil {sp['strict_energy_gross_MJ']/1000:.1f} GJ; material {sp['strict_material_kg']:.0f} kg")
    if s["health218"]:
        h = s["health218"]
        print(f"neighbour check: care {h['care']:.0f} + drugs {h['goods']:.0f} + ins {h['insurance']:.0f} = {h['health']:.0f} h")
    print("=" * W)
    return s


# ---- self-tests: each can fail ------------------------------------------------
def run_tests(use_exio_cache=True):
    ok = 0
    a = hs.part_a()
    assert abs(a["pce_total"] - 612) < 3, a["pce_total"]; ok += 1
    print(f"[ok] T1 PCE total {a['pce_total']:.1f} h reproduces 612 h")
    # T2 no category in two sets, and no goods category (1-32) in the service sets
    seen = []
    for cl, _ in list(STRICT.values()) + list(BROAD_EXTRA.values()):
        seen += cl
    # 62 (health insurance) is in BROAD_EXTRA finance only; not in STRICT
    assert len(seen) == len(set(seen)), "category in two sets"
    assert not (set(seen) & hs.GOODS_CATS), set(seen) & hs.GOODS_CATS
    ok += 1; print("[ok] T2 sets are disjoint and hold no goods category")
    # T3 strict set holds no drug/device category
    strict_cats = {c for cl, _ in STRICT.values() for c in cl}
    assert not (strict_cats & {27, 14}), "drugs or devices in strict set"
    ok += 1; print("[ok] T3 strict set holds no drugs or devices")
    if os.path.exists(CACHE_B) and use_exio_cache:
        b = json.load(open(CACHE_B))
        tot = b["parts"]["ALL"]["hours_dom"] + b["parts"]["ALL"]["hours_for"]
        assert abs(tot - TOTAL_PC) < 3, tot
        ok += 1; print(f"[ok] T4 EXIOBASE total {tot:.1f} h/cap reproduces {TOTAL_PC} h")
        s = assemble(a, b)
        hh = s["health218"]
        assert abs(hh["health"] - 218) < 3, hh["health"]
        ok += 1; print(f"[ok] T5 healthcare {hh['health']:.1f} h reproduces the neighbour's 218 h")
        care = s["rows"]["Healthcare services"]["hours_median_adult"]
        assert abs(care - hh["care"]) < 10, (care, hh["care"])
        ok += 1; print(f"[ok] T6 care services {care:.0f} h within 10 h of neighbour's {hh['care']:.0f} h")
        assert 0 < s["strict_share"] < s["broad_share"] < 1
        ok += 1; print("[ok] T7 0 < strict share < broad share < 1")
        rows = [f"{k}" for k in b["parts"]]
        fos = b["parts"]["ALL"]["energy_gross_MJ"] / 1000
        assert 30 < fos < 400, fos
        ok += 1; print(f"[ok] T10 fossil energy in all US consumption {fos:.0f} GJ/cap is in 30-400 GJ")
        sp = assemble(a, b, p93_pooled=True)
        assert sp["strict_hours"] < s["strict_hours"]
        ok += 1; print("[ok] T11 the pooled foreign ratio lowers the strict total")
        for k, v in s["rows"].items():
            if "frac_mat" in v:
                assert 0 <= v["frac_mat"] <= 1, (k, v["frac_mat"])
        ok += 1; print("[ok] T8 every materials-and-energy fraction is within 0-1")
        # T9: a deliberately wrong grouping must be caught: sum of group hours cannot exceed ALL
        gs = sum(b["parts"][g]["hours_dom"] + b["parts"][g]["hours_for"] for g in GROUPS)
        assert gs < tot, (gs, tot)
        ok += 1; print(f"[ok] T9 five-group hours {gs:.1f} < all consumption {tot:.1f}")
    else:
        print("[skip] T4-T9 need service_share_partb.json (run without --no-exio first)")
    print(f"\n{ok} self-tests passed.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--no-exio", action="store_true")
    a = ap.parse_args()
    run_tests() if a.test else report(use_exio=not a.no_exio)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
