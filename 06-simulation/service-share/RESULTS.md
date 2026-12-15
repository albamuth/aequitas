# service-share — results

> **Date:** 2026-12-09 · **Request:** `sr-20261103-of-the-1-380-h-yr-median-adult-anchor-us-met`

## 1. The question

> Of the 1,380 h/yr median-adult anchor (US method), what share is labour in services delivered to the person with no physical good handed over (healthcare, education, childcare, personal services, other)? Report hours and share by service category, with the BLS/PCE categories used, and separately the materials and energy those services consumed.

## 2. Outcomes declared before running

Full text: [`DECLARED.md`](DECLARED.md). D1, D2 and D4 were declared before run 1. D6 and D7 were declared after run 1 and before run 2 (run 1 had shown D1, D2, D4 values, so those three are not blind).

| # | Statement | Result |
|---|---|---|
| D1 (level) | Strict set is 20–40% of the anchor | **Held:** 24.5% (338 h), or 20.3% (280 h) at the pooled ratio |
| D2 (level) | Care services reproduce the neighbour's 180 h ± 10 | **Held:** 179.9 h |
| D3 | Education < care services | **Held:** 32.0 h < 179.9 h |
| D4 (level) | Hours in materials and energy supply are 15–40% of the set | **Held:** 16.1% (55 h); 52 h at the pooled ratio |
| D5 | 218 h healthcare figure < broad set | Held (plumbing check) |
| D6 (level) | Fossil-fuel energy of the strict set is 15–60 GJ | **FAILED low:** 14.0 GJ (13.0 GJ pooled) |
| D7 (level) | Strict set at pooled ratio is 18–25% | **Held:** 20.3% |

## 3. The numbers

PCE = BLS personal consumption expenditure category. Hours per median adult per year = (domestic BLS hours + foreign hours at the EXIOBASE ratio) × 1,380 / 1,276.18, the neighbour's scaling. Anchor = 1,380 h.

**Strict set: service delivered to the person, nothing physical handed over**

| Category | PCE numbers | Domestic h/person | Foreign ÷ domestic | **h / median adult** | **Share of 1,380** |
|---|---|--:|--:|--:|--:|
| Healthcare services (physicians, dental, paramedical, hospitals, nursing homes) | 41–45 | 123.2 | 0.35 | **179.9** | **13.0%** |
| Education (higher, school, vocational) | 67–69 | 19.4 | 0.52 | **32.0** | **2.3%** |
| Childcare, social services, religious activities | 72 | 25.1 | 0.35 | **36.7** | **2.7%** |
| Personal care and clothing services | 71 | 12.1 | 3.00 | **52.3** (18.3 pooled) | 3.8% (1.3%) |
| Other professional services | 70 | 8.7 | 3.00 | **37.7** (13.2 pooled) | 2.7% (1.0%) |
| **Strict total** | | | | **338** (280 pooled) | **24.5%** (20.3%) |

The 3.00 ratio comes from EXIOBASE's "Other services" product and is not credible for haircuts or legal work (see section 4, item 2). The pooled figure uses 0.40, the pooled ratio of health, education and recreation. **Read the strict total as a range: 280–338 h, 20–25%.**

**Broad set adds** (services, but not delivered to the person in the strict sense): recreation and clubs 32.6 h; household maintenance 34.5 (12.1 pooled); vehicle repair 25.5; transport 12.9; accommodation 15.9; finance and insurance 57.5 (includes health insurance, 5.5 h); telecom and post 11.1. **Broad total 529 h = 38.3%** (448 h = 32.4% pooled).

**Healthcare outside the strict set** (a physical good moves, or it is paperwork): drugs and devices 33 h, health insurance 6 h. With care services, 218 h = 15.8%, as `HEALTH_SHARE.md`.

**Materials and energy the strict set consumed**, per median adult per year. Each category takes the intensities of its EXIOBASE product, per hour of work in it.

| Category | Labour in materials and energy supply, h (share of the category) | Fossil-fuel energy content, GJ | Material extraction, kg |
|---|--:|--:|--:|
| Healthcare services | 35.3 (20%) | 8.8 | 1,746 |
| Education | 7.6 (24%) | 1.8 | 237 |
| Childcare, social, religious | 7.2 (20%) | 1.8 | 356 |
| Personal care services | 2.5 (5%) | 0.9 (0.3 pooled) | 116 (40) |
| Other professional | 1.8 (5%) | 0.7 (0.2 pooled) | 83 (29) |
| **Strict total** | **55 (16%)**; 52 pooled | **14.0**; 13.0 pooled | **2,537**; 2,407 pooled |

For scale: all US consumption in the same data is 465 h of 1,276 h (36%) in materials and energy supply, 132 GJ of fossil-fuel energy and 18,954 kg of extraction per person.

**What this means for the anchor.** The 1,380 h already includes these hours. If a network's essential list covered *every* strict-set service, the anchor would read 1,380 − 338 = **1,042 h** (1,100 h pooled). Foundations 4.5 puts on the receiver only a service that is not essential and that they asked for. So the drop is **up to** 338 h (280 h), reached only if the list holds all five categories. Healthcare alone is 180 h of that (218 h with drugs and insurance).

## 4. What this does not show

1. **It does not say which services land on a person.** That is each network's essential list (Foundations 4.2, 4.5). 24.5% is the ceiling of the drop under S1, not a prediction. A network that lists only emergency care drops far less.
2. **The foreign-hours ratio for personal and professional services is unreliable.** EXIOBASE gives 3.00 for "Other services", which would mean three foreign hours behind every domestic hour of a haircut. The pooled 0.40 is also a stand-in, not a measurement. The two bracket the answer, and 58 h of the strict total depend on which is right.
3. **"No physical good handed over" is a judgement at the category edge.** Dental, hospitals and nursing homes hand over materials and meals; "professional and other services" (PCE 70) holds legal, accounting and funeral work and some physical items. Education and social services were placed in the set by name. The line between strict and broad set is mine.
4. **The energy figure is a lower bound.** EXIOBASE 2022's energy extension is all zeros in the project's copy (sum of absolute values = 0). Energy here is fossil-fuel extraction × a typed heating value (IPCC defaults, rounded). It leaves out nuclear, hydro, wind, solar and biomass. D6 failed low for this reason, or because services are less energy-heavy than I expected; this run cannot tell which.
5. **The materials figure is mass extracted, not "consumed".** It sums domestic extraction of crops, fuels, ores and minerals along the supply chain, in kg. It includes biomass and water-free mass only, and it does not count the energy or materials in construction of the building (construction is in labour only).
6. **Per-capita values are scaled to the median adult by one ratio (1,380 / 1,276.18) for every category.** That assumes a median adult consumes services in the same proportion as the average person. Healthcare use is highly skewed by age, so the median adult's care share may differ.
7. **EXIOBASE counts household purchases only.** State-paid care and schooling sit in government final demand, so EXIOBASE's group figures (health 252 h, education 87 h per person) are not the BLS-based hours. Only ratios and intensities were borrowed from EXIOBASE.
8. **Every constant of the neighbour carries over:** 1,800 h per job-year, median = 0.80 × mean, and the anchor's built-in co-product division (Foundations 3.4a). Not re-examined.

## 5. Command and seed

```
python 06-simulation/service-share/service_share.py --test
python 06-simulation/service-share/service_share.py
```

No random numbers; no seed. Python 3.14, numpy, pandas, openpyxl, pymrio 0.6.3. Wall clock: about 3 minutes. New files: under 1 MB.
