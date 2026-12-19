# Declared outcomes: median lifestyle

Outcomes are written here before a run. A failed check stays in the record.

## Declared before the run (2026-12-19): the middle-fifth hours with paid leave taken out

**Why.** The hours table (EXIOBASE 3, 2022) counts each worker's usual week for 52 weeks, so it counts paid holidays as work. The project `essentials-by-category` measured this on 2026-12-18 and 2026-12-19: for 44 named countries the table's hours a worker were set beside the hours a worker of the national accounts (Penn World Table; Mexico from the OECD). The middle-fifth figures in `MIDDLE_FIFTH.md` use the table as it is. This run applies the same factors.

| Input | Measured or assumed | Source |
|---|---|---|
| One factor for each of the 44 named countries | Measured in another run | `../essentials-by-category/world_hours_pwt_result.json` (see that project's `RESULTS.md`) |
| The factor is the same for every industry of a country | **Assumed** | |
| The five "rest of" regions keep the table's hours | **Assumed** | |
| Everything else (surveys, ratios, the match of products to spending divisions) | As in `MIDDLE_FIFTH.md` | |

**Known before the run, so not predictions.** In the other project the hours behind everything a person gets fell by 13% for Germany, 13% for Japan, 10% for the European Union and 6.5% for the United States.

| Id | Check | Passes when |
|---|---|---|
| N1 (level) | Each of the 11 middle-fifth figures | falls by between 4% and 18% |
| N2 (level) | Germany, middle fifth | between 880 and 960 hours a person a year. It was 1,048 |
| N3 (level) | United States, middle fifth | between 1,000 and 1,070. It was 1,104 |
| N4 (order) | The highest of the 11 | is still the Netherlands |
| N5 (order) | The lowest of the 11 | is France, Germany or Austria |

**What it cannot show.** Whether one factor fits every industry of a country. The hours of the "rest of" regions, which supply a large part of what small open countries buy.
