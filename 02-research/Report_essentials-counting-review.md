# Review: did counting in hours oversimplify the essentials?

**Version:** 0.3
**Date:** 2026-12-24
**Type:** review of [Report: the essentials of life](Report_essentials-produced-needed-lost.md) (version 0.13) and [The work behind the essentials of life](Report_essentials-for-readers.md) (version 0.5), with a plan for revising both
**Method:** seven helpers each took a part of the report and asked one question. One of them measured food by food group from the tables on disk. The other six searched published sources. Ten of their key figures were then opened again and checked. The new run is `food_groups.py` in [`06-simulation/essentials-by-category/`](../06-simulation/essentials-by-category/RESULTS.md).

## The question

**For each essential: did counting in hours make the need, the supply, or the comparison between them look simpler than it is?**

The author raised it on 2026-12-21 about food. The report set the 323 billion hours behind the food above the need beside the 110 billion hours of missing teachers and health workers, and called the first "three times as much". The author's objections: nutritious food takes far more work than plain calories; farming in poorer regions takes many hours and those hours are not spare; US farm hours are counted too low; fertiliser rests on fossil fuel; and produce shipped far goes unsold.

## Marks used here

| Mark | Meaning |
|---|---|
| **M** | Measured here from a table read whole |
| **R✓** | Read on the source page, and opened again and checked on 2026-12-22 |
| **R** | Read on the source page by a helper, not yet opened again |
| **S** | Seen in a search summary only. Not to be used until read |

## The answer in short

**Yes, in every essential.** Three faults repeat.

1. **The need was one number in one unit.** Calories hid fruit and vegetables. Floor area hid water, toilets, walls and tenure. A count of health workers hid where they are and which line was used.
2. **Work outside the paid table was missing.** Fetching water, collecting firewood, building one's own home, small-scale mining, picking waste for recycling, children's farm work, and the care of the sick and old at home.
3. **A world total was set against a need that is local.** Surplus food in one region does not feed people in another. Trained nurses without jobs in Africa do not fill posts in Europe.

| Essential | What the report simplified | What changes |
|---|---|---|
| Food | Need in calories only; food above the need assumed to have the average mix | Hours above the need fall from 323 billion to a range of about 60 to 323 billion. Fruit and vegetables are short in Africa and South Asia |
| Clothing | "No need in kilograms was found" | A published need exists: 4 kg of new clothing a person a year. The EU's 8 kg is 4 kg above it, about 17 of its 79 hours, not 67 |
| Housing | Need as floor area; shortage set against one year's building | Floor is one part of adequate housing. The shortage takes about 9 years of building homes beyond population growth, not 3.5 |
| Water | 0.6 billion paid hours | Women and girls spend about 73 billion hours a year fetching water |
| Sanitation | 11 billion paid hours | The workforce has never been counted. Bangladesh alone has 5 to 6 million sweepers |
| Medical care | Need from one line, 4.45 workers per 1,000 | The gap is 11 to 37 million by the line chosen. In nine African countries 30% of trained health workers have no job |
| Education | "44 million teachers missing" | The 44 million include replacements for teachers who leave by 2030 |
| Transport | Need from distance to a road | Access in travel time is the measure the sources use |
| Energy | Energy supply set against a need for delivered energy | Like with like: 53 GJ of final energy a person a year against a need of about 17 GJ |
| Materials | "About twice the need" | The 6-tonne need includes food and fuel, counted again here. Small-scale mining is missing from the hours |

## 1. Food

### Need

**The need of 2,353 kcal counts energy only.** WHO sets at least 400 g of fruit and vegetables a person a day. By 2015, countries holding 55% of the world's people had that much on average, and 36% met the stricter targets by age (R✓, [Mason-D'Croz and others 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6637854)).

| Fruit and vegetables reaching the shop, grams a person a day, 2022 | |
|---|--:|
| World | 643 (M) |
| Africa | 369 (M) |
| Eastern Africa | 282 (M) |
| Southern Asia | 385 (M) |

These are before waste in the home. 2.69 billion people could not afford a healthy diet in 2025 (R, [FAO, on The State of Food Security and Nutrition 2026](https://www.fao.org/newsroom/detail/un-report--global-hunger-levels-ease-for-third-consecutive-year-as-regional-disparities-persist/en)).

### Hours above the need

**The 323 billion hours rest on a convention: the food above the need has the same mix as all the food at the shop.** Most of the extra calories are sugar and vegetable oil, which take few hours.

| Crop group, world, 2022 | Hours per million kcal (M) |
|---|--:|
| Cereals | 26 |
| Oil crops | 31 |
| Sugar crops | 35 |
| Roots, pulses, nuts, vegetables and fruit (one product in the table) | 362 |

**In plain words: a calorie of vegetables or fruit takes about 14 times the work of a calorie of grain.**

| Hours behind the food above the need, world (M) | Billion hours |
|---|--:|
| Today's convention: the same mix as all food | 323 |
| The cheapest calories are the ones above the need, four ways of reading the table | 58 to 99 |

The low end is too low for China and Africa, where the table's split between crops is broken (China's wheat has 0 hours).

**Hunger.** 645 million people were hungry in 2025, 7.8% (R, the FAO page above). If food is shared as unevenly as it is now, keeping everybody above a hunger line needs a reserve above the average. With a reserve of 400 kcal a person a day, the hours above the need fall to 48 to 129 billion (M). India and Africa outside South Africa then have no food above the need.

**Closing the fruit-and-vegetable gap is small in hours.** Africa outside South Africa reaches the shop with 360 g a day. Lifting it to 400 g takes 3.4 to 7.7 billion hours a year (M).

### Supply

- **US farm hours are too low.** 42% of hired US crop workers who are not on guest visas had no work authorisation in 2021–22. In 2024, about 680,000 of 1.93 million hired farm workers had none, and 203,000 guest workers were outside the main count of payroll jobs (R✓, [Congressional Research Service, IF12979](https://www.everycrsreport.com/reports/IF12979.html)). That is a gap in the count of workers. The low US farm row in the hours table probably has a different cause: many farm workers are filed in the forestry row ([the report](Report_essentials-produced-needed-lost.md), section 16).
- **Worldwide, farm work is mostly informal, and it is inside the employment count** (R, [ILO](https://www.ilo.org/resource/news/more-60-cent-worlds-employed-population-are-informal-economy)). Growing food for one's own family is not counted as employment, by the labour standards of 2013 (R, [ILO, own-use production work](https://www.ilo.org/resource/own-use-production-work)). 138 million children worked in 2024, 61% of them in farming (R, [ILO](https://www.ilo.org/resource/other/2024-global-estimates-child-labour-figures)). **So food hours in poor regions are probably too low, not too high.**
- **Fertiliser:** making ammonia uses about 2% of the world's final energy (S). Its supplier hours are in the table. The report should say that the input is fossil fuel.

### Loss

| Lost between harvest and shop, 2023 | Share |
|---|--:|
| Fruit and vegetables | 25.4% |
| Cereals and pulses | 8.4% |
| All food | 13.3% |

(R✓, [FAO, indicator 12.3.1](https://www.fao.org/sustainable-development-goals-data-portal/data/indicators/1231-global-food-losses).) Another 1.2 billion tonnes, 15.3% of production, is never harvested, and 58% of that is in Europe, North America and industrial Asia (R, [WWF, Driven to Waste, 2021](https://files.worldwildlife.org/wwfcmsprod/files/Publication/file/4jqn8wgjtl_driven_to_waste_summary.pdf)). US supermarkets lost 12.6% of fresh fruit and 11.6% of fresh vegetables in 2011–12 (R, [USDA ERS, EIB-155](https://ageconsearch.umn.edu/record/262142/files/59692_eib155.pdf)). No source measured the part played by distance and unripe picking.

### Europe and the United States

The author's claim: Europe is a better model for farming. Its food is better, much of it local, and it subsidises fossil fuel less.

| Point | Evidence | Result |
|---|---|---|
| Diet | Grams a person a day, EU-27 against US: vegetables 376 / 350, fruit 290 / 497 (US includes juice). Kilocalories from sugar 397 / 594, from oils 517 / 763 (M) | **Mixed.** Less sugar and oil; no more fruit and vegetables |
| Local | EU production as a share of supply: vegetables 0.85, fruit 0.80. Germany: 0.21 and 0.29 (M). 96% of EU soybean meal comes from outside the EU (S) | **True for the EU as a whole.** Not for Germany. Feed is imported |
| Rules | 72 pesticides used in the US are banned or being withdrawn in the EU (S). The EU bans growth hormones in beef | **Supported** |
| Farm labour | 272,000 of Germany's 937,000 farm workers were seasonal in 2019–20 (R, [Destatis](https://www.destatis.de/EN/Press/2021/05/PE21_N028_411.html)). Abuse of migrant harvest workers is reported in Italy and Spain (S) | **Not different** |
| Subsidy | EU farm support is a larger share of farm receipts than US support (S). EU fossil-fuel subsidies were €123 billion in 2022 (S); the US figure in the OECD's list was USD 14 billion (S). The two use different methods | **Not supported for 2022.** Needs the OECD figures by country, read on the page |

## 2. Clothing

- **A need in kilograms exists:** 4 kg of new clothing a person a year, and 80 kg of washing (R✓, [Millward-Hopkins and others 2020](https://eprints.whiterose.ac.uk/id/eprint/165448/8/1-s2.0-S0959378020307512-main.pdf), Table 2). The figure is a wardrobe divided by its lifetime, so durability is already in it.
- **The EU buys 8 kg of clothing a person a year** (R, already in the report). 4 kg is above the need. At 4.2 hours a kg that is about **17 hours**. The report's "67 of those hours replace textiles that were thrown away" counts replacing worn-out clothing as waste.
- **Washing is unpaid work.** US adults spend 0.17 hours a day on laundry (R, [BLS American Time Use Survey](https://www.bls.gov/charts/american-time-use/activity-by-hldh.htm)): about 62 hours a year each, 17.6 billion hours for 283 million adults, beside about 35 billion paid hours behind US clothing (M).

## 3. Housing and buildings

- **"Inadequate housing" is not mostly a lack of floor.** The UN measure has seven parts: tenure, services, cost, habitability, access, location and culture. Its crowding standard is at most 3 people to a room of at least 4 m² (R, [SDG 11.1.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-11-01-01.pdf)). A home counts as inadequate when it costs more than 30% of income, which is a money test.
- **The shortage against what is built.** The 4.6 billion m² a year is the net growth of the stock, and homes are 77% of floor area (R✓, [GlobalABC key messages](https://globalabc.org/sites/default/files/resources/2026-05/key-messages-global-status-report-building-construction.pdf)). So 3.5 billion m² of homes are added a year. The world's people grew by 70.3 million from 2022 to 2023 (R✓, UN estimates on Our World in Data). At 26 m² each they take 1.8 billion m². **The shortage of 16.1 billion m² then takes 16.1 ÷ 1.7 = about 9 years, not 3.5.**
- **Some empty homes are needed** so that people can move. A balanced market has 2% to 3% empty (R). Of Germany's 1.9 million empty homes, 20% had been empty under 3 months, 24% were being built or renovated, and 4% were waiting to be pulled down (R, [Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/Zensus2022-Pressemitteilungen/PM_zenus2022_46.html)).
- **Building one's own home is not counted as employment** (R, ILO, above). In Tanzania most homes are built by their owners (R). Hours behind housing in poor regions are counted too low.
- Construction employs about 9% of the world's workers (R, GlobalABC), not the 7% now in the report (S).

## 4. Water

- **Women and girls spend about 200 million hours a day fetching water** (R✓, [UNICEF, 2016](https://www.unicef.org/press-releases/unicef-collecting-water-often-colossal-waste-time-women-and-girls)). That is 73 billion hours a year, about **120 times** the 0.6 billion paid hours in the table. 
- **Water mains, sewers and wells are filed under construction** (R, [UN classification ISIC 4220](https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/27/4220)).
- **Water is local and seasonal.** 4.0 billion people face severe water scarcity for at least one month a year (R✓, [Mekonnen and Hoekstra 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4758739/)). A world total of water withdrawn says little about them.

## 5. Sanitation

- **No world count of sanitation workers was found.** Bangladesh alone has an estimated 5 to 6 million sweepers (R✓, [World Bank, ILO, WaterAid and WHO, 2019](https://cdn.who.int/media/docs/default-source/wash-documents/health-safety-dignity-of-sanitation-workers.pdf)). The table's 11 billion hours equal about 5.5 million full-time workers for the whole world, so the row is not a measurement.
- **Pits are often emptied by hand**, informally, by very poor and low-caste workers (R, the same report).
- The short version gives sanitation 0.1% of world hours and section 7 gives 0.2%. 11 ÷ 7,344 = 0.15%.

## 6. Medical care

| Line used for the need | Health workers short | Source |
|---|--:|---|
| 4.45 doctors, nurses and midwives per 1,000, by 2030 | about 11 million | report, R |
| 9.13 per 1,000, for a service coverage index of 80, in 2019 | 37.0 million (43.2 with dentists and pharmacists) | R✓, [Lancet 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9168805) |

- **The gap is where the shortage is.** The WHO's Africa region expects a shortage of 5.85 million by 2030 (R✓, the WHO Africa report below).
- **Trained workers without jobs.** In nine African countries, 99,013 of 329,785 trained health workers had no job in 2024, 30%. On graduation, 69% of new nurses had none (R✓, [WHO Africa, State of the Health Workforce in Africa 2026](https://www.afro.who.int/sites/default/files/2026-05/State%20of%20the%20Health%20Workforce%20in%20Africa%202026.pdf)). Part of the shortage is posts that nobody pays for.
- **Rich countries draw on poor countries' training.** In high-income countries 23% of nurses were born abroad (R, [State of the World's Nursing 2025](https://iris.who.int/server/api/core/bitstreams/a4173924-a18f-49b6-8bd1-9c2a4a098980/content)).
- **Training takes years.** A nursing course lasts 3 years in 53% of countries and 4 years in 31% (R, the same report).
- **Care at home is outside the count.** The world lacks 13.6 million long-term-care workers, and family members, mostly women, do up to 80% of such care unpaid (R, [ILO 2015](https://www.ilo.org/resource/news/more-half-worlds-older-persons-lack-quality-long-term-care)).
- **A link in section 8 is broken:** the WHO nursing news page returned an error on 2026-12-22. The State of the World's Nursing 2025 report has the same figures.

## 7. Education

- **The 44 million teachers are "new posts plus replacements for teachers who leave"**, by 2030 (R✓, [Commonwealth of Learning, on UNESCO 2024](https://col.org/chogm26/tp04/)). They are not 44 million teachers missing today. The split between new posts and replacements is not on that page (S). UNESCO's own table must be read before it is used.
- **Children in school are not all learning.** 70% of 10-year-olds in low- and middle-income countries could not read a simple text in 2022, a modelled figure (R, [World Bank](https://www.worldbank.org/en/news/press-release/2022/06/23/70-of-10-year-olds-now-in-learning-poverty-unable-to-read-and-understand-a-simple-text)).

## 8. Transport

- **Distance to a road is not the need.** The World Bank, which keeps the figure, says full road access should not be a target, and has data for about 30 countries (R, [SDG 9.1.1 metadata](https://unstats.un.org/sdgs/metadata/files/Metadata-09-01-01.pdf)). Time to reach a clinic, a school and a market is the better measure.
- **Parked cars are part of what a private car is.** The useful measure of spare capacity is the number of vehicles needed for the same trips (S, an OECD model for Lisbon).
- **Unpaid travel and carrying** are outside the table, as housework is.

## 9. Energy

| Like with like, 2022 | Exajoules | Gigajoules a person |
|---|--:|--:|
| Energy supplied, before power plants and engines | 619.2 | |
| Final energy, delivered to users | 426.0 | |
| Final energy, for each person | | 53 |
| A decent life, Kikstra and others 2021 (for 2040, 9.2 billion people, today's machines) | 156 | 17 |

(R✓, [UN Energy Statistics Pocketbook 2025](https://unstats.un.org/unsd/energystats/pubs/documents/2025pb-web.pdf); R✓, [Kikstra and others 2021](https://iopscience.iop.org/article/10.1088/1748-9326/ac1c27).) **The report set the first row against the last.** The decent-life figure covers a basket of food, home, health, school, phones and travel. Government, research and leisure are outside it, so the rest of the 53 GJ is not all surplus.

- **"The United States rejects 66% as waste heat"** describes how today's power plants and engines work (R, [Brockway and others 2024](https://eprints.whiterose.ac.uk/id/eprint/217800/), on energy from primary to final to useful). The part that could be avoided is the gap to better machines. Worldwide, 31% of the supply is used up before it reaches a user (R✓, UN Pocketbook).
- **Wood energy is missing from the hours.** 2.1 billion people cook with open fires or poor stoves, and women and children usually collect the firewood (R✓, [WHO](https://www.who.int/news-room/fact-sheets/detail/household-air-pollution-and-health)). Collecting firewood for the family is own-use work (R✓, ILO). A count of 45 million full-time jobs in African wood energy was not found on the FAO page, so no hours figure is used.

## 10. Materials and mining

- **The 6-tonne need includes food (2.3 t) and travel (1.6 t)** (R, already in the report). So "100 against 48 billion tonnes" counts food and fuel a second time.
- **Small-scale mining is missing from the hours.** At least 44.75 million people work in it, in more than 80 countries (R✓, [World Bank and Delve, 2020](https://documents1.worldbank.org/curated/en/884541630559615834/pdf/Delve-2020-State-of-the-Artisanal-and-Small-Scale-Mining-Sector.pdf)). The same report estimates 70.5 billion hours a year, from 42 million workers and assumed hours (Table 1). The table has 3.1 to 3.4 billion hours for all mining of non-fuel minerals (M). **The sentence "47 billion tonnes of sand and stone come from 0.04% of the world's work" is withdrawn.**
- **Waste pickers do much of the world's recycling.** There are 15 to 20 million of them (R✓, [WIEGO](https://www.wiego.org/waste-pickers)). A 2020 study estimates that they collect 58% of the plastic gathered for recycling.
- **A published hours need exists.** For the United Kingdom, a decent life needs 18 hours a week of work a person, against 65 now (R, abstract only, [McElroy and O'Neill 2025](https://arxiv.org/abs/2411.06337)). Read the method before using it.

## 11. The hours table itself

- **Informal work is in the table.** 57.8% of the world's workers were informal in 2024 (R, [UN SDG report 2025](https://unstats.un.org/sdgs/report/2025/goal-08/)), and the table's labour accounts include the self-employed and family workers (R, [Stadler and others 2018](https://richardw.folk.ntnu.no/papers/Stadler_et_al-2018_EXIOBASE%203%20Developing%20a%20Time%20Series%20of%20Detailed%20Environmentally%20Extended%20Multi-Regional%20Input-Output%20Tables.pdf)). Its split by industry for 2022 is projected from older data.
- **Work for one's own household is not in it:** growing one's own food, fetching water and wood, building one's own home, and most children's work.
- **The release matters.** An earlier release of the same table gave 9.65 trillion hours for 2021 (R, [Hickel and others 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11286830)). That is about 2,800 hours a worker, which is not plausible, so the report's 7.6 trillion holds. The report should name its release, 3.10.2.
- **Unpaid care.** "Data from 64 countries representing two thirds of the world's working age population show that 16.4 billion hours per day" go to unpaid care (R✓, [ILO 2018](https://www.ilo.org/resource/news/ilo-calls-urgent-action-prevent-looming-global-care-crisis)). The page does not say whether that is a world total. Unpaid work is then 0.8 to 1.2 times paid work.
- **An hour does not make the same thing everywhere.** Tractors and farm buildings are booked as investment, so their hours are not in the food hours. A surplus in one region cannot be set against a need in another in hours alone.

## 12. The plan for revising the report

**Both versions of the report change together.** Nothing is changed until the author agrees.

| Report section | Change |
|---|---|
| Short version, table | Each row gets the corrected need and the unpaid work. Energy row: final against final. Hours above the food need: a range, 60 to 323 billion |
| Short version, "six things" | Point 1: calories are in surplus, fruit and vegetables are not; materials and energy no longer "about twice". Point 3: the gaps are small in world hours, and large where they are. **The comparison with food hours is removed.** Point 6: unpaid work is 0.8 to 1.2 times paid work |
| 3. Food | Need by food group; the range of hours; hunger for 2025; loss by food group; US farm labour; a box on Europe and the United States |
| 4. Clothing | The need of 4 kg; 17 hours above the need, not 67; unpaid washing |
| 5. Housing | Floor as one part of adequacy; about 9 years; a normal share of empty homes; homes built by their owners |
| 6. Water | The hours spent fetching water; local scarcity |
| 7. Sanitation | The workforce is not counted; 0.15% |
| 8. Medical care | The need as a range by line; trained workers without jobs; migration; care at home; fix the broken link |
| 9. Education | What the 44 million are; learning |
| 10. Transport | Access as the need; unpaid travel |
| 11. Energy | The like-for-like table; waste heat; wood energy |
| 12. Materials | Food and fuel taken out of the need; small-scale mining; waste pickers |
| 13 and 16 | Name the table's release; what the table leaves out |
| 14. Unpaid work | The range 0.8 to 1.2 |

**Every figure marked R or S above is opened before it goes into the report.** Figures marked S stay out.

**Other documents to check for the old figures:** the Overview and Measurements both took figures from this report on 2026-12-19.

## 13. What is still open

1. UNESCO's own table for the 44 million teachers.
2. The OECD and IMF figures for fossil-fuel subsidies by country, read on the page.
3. The method of McElroy and O'Neill 2025, for the first published figure of hours needed.
4. A need by food group for each region, in place of one calorie figure, and the hours above it. EAT-Lancet 2025 has the food groups.
5. Time-use surveys for fetching water and firewood and for building one's own home (India, Ethiopia, Nigeria).
6. A count of the people working in wood energy outside Africa.
