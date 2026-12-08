# Services off the receiver: two lists, two care figures — result

> **Version:** 0.1 · **Date:** 2026-12-08
> **Run:** `python 06-simulation/stable-band/stable_band_services.py > 06-simulation/stable-band/SERVICES_RUN.txt` · **Self-tests:** `python 06-simulation/stable-band/stable_band_services.py --test`, 6 pass
> **Transcript:** [`SERVICES_RUN.txt`](SERVICES_RUN.txt) · **Declared first:** [`SERVICES_DECLARED.md`](SERVICES_DECLARED.md)
> **Request:** `sr-20261129-addendum-to-sr-20261128-us-method-stable-ban` · **Seeds:** population 7, age seeds 11–15

## 1. The question

> Addendum to sr-20261128 (same population, gate and settings). Run two essential lists separately: (a) care and schooling only, and (b) all four services. Run each with care subtracted at 253 h and at 218 h. Add one arm where the services use no gated capacity. At F = 2 report one-day and cumulative rho* beside the matched lower edge: 595/730 = 0.815 for list (a), 523/730 = 0.716 for list (b).

**Terms.** ρ\* is the highest debit tolerance at which the gate still rations (admitted units ≤ capacity `R_max` = 56,446 units, of 66,407 wanted). A unit is one median year of lifestyle, 1,380 h. `S` is the hours of the list taken off the receiver's debit. `s` = S/1,380.

**Model.** Each person's listed services are `s·w` units, never refused. Gated request is `(1 − s)·w`. Past debit is rebuilt at `1,380 − S` h/yr. **cap** arm: service units count against `R_max`. **nocap** arm (the literal "no gated capacity"): they do not, so all 56,446 units are for gated goods. **nocap_scaled** (my addition): they do not, and `R_max` is cut to `(1 − s)·R_max`.

## 2. Declared before running

| # | Declared | Result |
|---|---|---|
| D1 (level) | `S` = 0 reproduces 1.017 / 0.330 | **Held** on a 6,000-person copy, within 0.005 (self-test 1). Not re-run on the full 60,000 |
| D2 (level) | cap, care 253, F = 2: list a in [0.60, 0.78], list b in [0.50, 0.72] | **Held.** 0.642 and 0.569 |
| D3 (level) | cap, care 218: a in [0.62, 0.80], b in [0.52, 0.74] | **Held.** 0.679 and 0.604 |
| D4 (level) | nocap: censored above 4.0 in all cases | **Held.** All 8 cells censored (F = 2 and 10) |
| D5 | nocap_scaled = (1 − s) × 1.017 within 0.01 | **Held.** 0.766, 0.792, 0.713, 0.739 against 0.766, 0.792, 0.713, 0.740 |
| D6 | cumulative within 5% of one-day | **Held.** Largest ratio 1.005 |
| D7 | list b < list a, care 253 < care 218 | **Held** at both F |

## 3. The numbers

**Absolute.** 60,000 people want 66,407 units; capacity 56,446 (85%). Cumulative values are the mean over five age seeds; sd ≤ 0.0001 in every cell (age draws only; the population was not varied).

### 3.1 F = 2, beside the matched lower edge

| List | Care | `S` h | Services' units (s × 66,407) | **cap**: one-day / cumulative ρ\* | **nocap**: one-day / cumulative | nocap_scaled | Lower edge (to upper) | Band, cap arm |
|---|--:|--:|--:|--:|--:|--:|--:|---|
| a | 253 | 340 | 16,362 | **0.642 / 0.643** | ≥ 4.0 / ≥ 4.0 | 0.766 | 0.815 (0.856) | **Closed** |
| a | 218 | 305 | 14,675 | **0.679 / 0.679** | ≥ 4.0 / ≥ 4.0 | 0.792 | 0.815 (0.856) | **Closed** |
| b | 253 | 412 | 19,826 | **0.569 / 0.572** | ≥ 4.0 / ≥ 4.0 | 0.713 | 0.716 (0.758) | **Closed** |
| b | 218 | 377 | 18,142 | **0.604 / 0.606** | ≥ 4.0 / ≥ 4.0 | 0.739 | 0.716 (0.758) | **Closed** |

*"Closed" = ρ\* below the lower edge. The cap arm is below even the bottom of each edge range in every row.* For comparison the no-services figure is 1.017 / 1.017.

**nocap:** gated wants are 46,581–51,730 units, below `R_max` = 56,446. The gate never has to ration for capacity, so ρ\* is above 4.0 and **both bands are open**. This comes from the capacity being left unchanged. It does not say the gate is idle; below ρ\* nothing is tested.

### 3.2 F = 10 (context)

| List | Care | cap: one-day / cumulative | nocap | nocap_scaled |
|---|--:|--:|--:|--:|
| a | 253 | 0.219 / 0.219 | ≥ 4.0 | 0.249 |
| a | 218 | 0.230 / 0.230 | ≥ 4.0 | 0.257 |
| b | 253 | 0.197 / 0.197 | ≥ 4.0 | 0.232 |
| b | 218 | 0.208 / 0.208 | ≥ 4.0 | 0.240 |

Lower edges at F = 10 with the same baskets: 595/3,650 = 0.163 (to 0.171) for a; 523/3,650 = 0.143 (to 0.152) for b. **cap ρ\* sits above both, so the band is open at F = 10 in every cell.**

### 3.3 Against the requester's declarations

| Requester declared | Result |
|---|---|
| List (a) closed at both care figures, services using capacity | **Held** (0.643, 0.679 < 0.815) |
| List (b) not predicted | **Closed at both** (0.572, 0.606 < 0.716) |
| Services using no capacity: ρ\*(2) stays near 1.017, both bands open | **Bands open, ρ\*(2) not near 1.017.** nocap is above 4.0. Only a capacity cut by the same share (nocap_scaled) gives a finite figure, 0.713–0.792, not 1.017. In that variant list (a) is closed (0.766, 0.792 < 0.815) and list (b) is **closed at care 253 (0.713 < 0.716, margin 0.003) and open at 218 (0.739)** |

## 4. What this does not show

1. **Whether listed services use gated capacity.** Both readings are reported. The cap arm closes all four F = 2 bands. The nocap arm opens them, by leaving `R_max` unchanged while the gated demand falls. german-prime-sweep RESULTS limit 9 says this premise is a reading. Foundations 3.9 says the hours people can work are scarce, which favours cap.
2. **That services scale with wants.** Each person's service units are `s·w`, so a person who wants more lifestyle also uses proportionally more care and schooling. Real care use is not proportional to consumption. A flat per-person service figure would change who is rationed.
3. **That capacity is 85% of wants, or that services come out of the same capacity as goods.** `R_max` is held at the old figure. nocap_scaled shows the edge moves with it and is arithmetic (1 − s) × 1.017.
4. **Anything about the population seed, deaths, births or later joining.** One population, everyone joins on day one, M = 100.
5. **The F = 10 lower edges are my arithmetic** (basket ÷ 3,650), the same form as the request's 595/730. I did not re-read Foundations 5.3's table for F = 10.
6. **Cumulative equals one-day by construction,** since past debit equals the later rate (968 to 1,100 h/yr). The ratio 1.000–1.005 is not evidence about real life histories.
7. **D1 on the full population.** The check that S = 0 gives 1.017 / 0.330 ran on 6,000 people. The earlier KAPPA run holds the full-population values.

## 5. Re-run

```
python 06-simulation/stable-band/stable_band_services.py --test
python 06-simulation/stable-band/stable_band_services.py > 06-simulation/stable-band/SERVICES_RUN.txt
```

Seeds: population 7, age seeds 11–15. About 10 minutes. New files: under 100 KB.
