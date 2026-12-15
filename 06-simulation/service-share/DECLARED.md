# service-share — outcomes declared before the first run

> **Date:** 2026-12-09, written before `service_share.py` was run.

**Strict set** = PCE (personal consumption expenditure) categories where a service is delivered to the person and no physical good is handed over: care services 41–45, education 67–69, social services and religious activities 72, personal care and clothing services 71, professional and other services 70. The **broad set** adds recreation, household maintenance, vehicle repair, transport, accommodation, finance and telecom. Hours = domestic (BLS) + foreign (EXIOBASE ratio), scaled to the 1,380 h anchor as `health_share.py` does.

| # | Statement | Kind |
|---|---|---|
| D1 | The strict set is **20–40%** of the anchor (276–552 h) | **Level** |
| D2 | Care services (41–45) reproduce `health_share.py`: **180 h ± 10** | **Level** (can fail if my code drifts from the neighbour) |
| D3 | Education (67–69) is smaller than care services | Change |
| D4 | The part of the strict set's hours that sits in goods, energy and utilities supply (materials and energy, counted in labour) is **15–40%** of the set's hours | **Level** |
| D5 | Strict set + drugs/devices/insurance (the 218 h healthcare figure) is below the broad set | Change (can fail only if classes overlap, so it is a plumbing check) |

**Added after the first run, before the second.** The first run showed D1, D2 and D4 values (338 h = 24.5%, 180 h, 16.1%), so those three are not blind. It also showed two faults: EXIOBASE's `energy/F.txt` is all zeros, and its foreign ratio for "Other services" is 3.00, which is not credible for haircuts. Fixes: energy is read as fossil-fuel extraction × heating value; the strict total is reported at both the EXIOBASE ratio and a pooled ratio.

| # | Statement | Kind |
|---|---|---|
| D6 | Fossil-fuel energy in the strict set is **15–60 GJ** per median adult per year | **Level** (set before it was measured) |
| D7 | At the pooled ratio the strict set is **18–25%** of the anchor | **Level** (set before it was measured) |

If D1 fails high (>40%), S1 would cut the anchor by more than 40%, and the 1,162 h figure in Foundations 3.9 would be one part of a much larger change. If D1 fails low (<20%), healthcare dominates the services and the 218 h note already covers most of it.
