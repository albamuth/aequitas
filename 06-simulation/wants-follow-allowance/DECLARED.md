# Declared before the first run — 2026-12-05

Request: `sr-20261124-at-rho-1-0-sweep-f-2-3-78-6-10-14-at-the-us-`. Written before any number was produced.

**Outcomes**

| # | Kind | Statement | Would be wrong if |
|---|---|---|---|
| O1 | change | At F = 10, German method, m = 0.35, k = 0.83, output < wants (the author's call) | output/wants ≥ 0.999 |
| O2 | **level** | At that cell, output/wants lies in **0.45 – 0.75** | it lies outside that range |
| O3 | **level** | At F = 2, US method, m = 0, k = 0, output/wants lies in **0.60 – 0.85** (the physical envelope is 0.85 of today's wants and wants rise at F = 2) | outside that range |
| O4 | change | More m lowers output at fixed k (people work less) | output does not fall |
| O5 | level | At F = 10, US, m = 0.35, k = 0.83, the physical envelope or the Q1B cap binds, not "wants met" | ratio ≥ 0.999 |

**Choices fixed before running (each is a limit of the result, listed in RESULTS.md):**
- Allowance = ρ·(F + work)·365 h/yr; a person reaches a fifth when allowance ÷ yearly median hours ≥ that fifth's spend ÷ the middle fifth's spend. Wants = max(own want, that fifth's level). No extrapolation past the top fifth.
- Energy: no per-category energy table exists in the repo (Q6.md line 82: energy satellite empty). The energy-and-materials ceiling is one total, the number stable_band_kappa / stable_band_methods use (0.85 × baseline wants for the US; × 1380/883 for Germany). Per-category energy: **Blocked**.
- Hours per category: `track1_by_category.py` domestic hours ÷ CE per-person spend, rescaled so the middle fifth's mix = 1 median lifestyle (1,380 h US, 883 h DE).
- Q1B cap: total hours worked per head, old plus new, ≤ 1,202 h/yr (upper edge).
- Seed 7, N = 60,000 (stable_band defaults).
