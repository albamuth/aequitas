# The work behind the essentials of life

**What people need, what the world makes, and what is lost, counted for one person and one day**

**Version:** 0.5
**Date:** 2026-12-19
**Type:** research paper for general readers
**Full record:** [Report: the essentials of life](Report_essentials-produced-needed-lost.md) has every figure with its source, its year and a mark for how well it was checked. The figures for one person and one day are computed by `per_person_per_day.py` in [`06-simulation/essentials-by-category/`](../06-simulation/essentials-by-category/RESULTS.md).

## Abstract

This paper counts the work that the world does to provide the essentials of life: food, clothing, housing, water, sanitation, medical care, education, transport, energy and materials. For each essential it sets the amount a person needs beside the amount the world makes, the amount that is lost or unused, and the number of people who go without. It counts in physical units and in hours of work. It does not use money.

The world does 2 hours 33 minutes of paid work a day for each person alive. About 2 hours of that are behind the ten essentials. In food, energy and materials the world makes about twice the amount that published studies of a decent life ask for. About 4 people in 10 still have inadequate housing, 4 in 10 have no safe toilet, and almost 6 in 10 are not covered by essential health services. The teachers and health workers that the world lacks are 1 worker in 62. A rich region gets 1.5 to 1.9 hours of work for each hour that it works. Unpaid care and housework adds 2 hours 48 minutes a day for each adult in ten large countries. The study cannot yet give one total for the hours that the essentials need.

## 1. Introduction

A common belief holds that *there is not enough to go around*. People who hold it expect that a decent home, clean water, a doctor and a school for every person would take far more work and far more material than the world has. The belief can be tested against published counts, one essential at a time.

This paper makes that test. Its purpose is to show how much is produced, so that we may know how much is lost. It takes ten essentials of life in turn: food, clothing, housing, water, sanitation, medical care, education, transport, energy and materials. For each one it reports five things.

1. **Need.** The amount one person needs, from a published standard.
2. **Made.** The amount the world makes now.
3. **Where it goes.** People, animals, fuel, stock or loss.
4. **Who goes without.** The people who have less than the need.
5. **Work.** The hours of work behind it.

The paper counts in two units. The first is the physical unit of each essential: kilocalories of food, litres of water, square metres of floor, kilograms of fibre. The second is the hour of work. Money is not used, because a sum of money does not say how much was made or how long anybody worked.

The hour is the unit of Aequitas, the accounting system that this study serves. Aequitas records the time a person spends working, and it counts the cost of a thing as all the work that was used up to make it. A study of what the essentials cost in Aequitas is therefore a study in hours.

**One person, one day.** World totals are hard to picture. The world's paid work is 7,344 billion hours a year, and few readers can see what that means. So this paper divides each total by the number of people and by the 365 days of a year. 7,344 billion hours, divided by 7.9 billion people, is 929 hours for each person each year. Divided by 365 days, that is 2 hours 33 minutes a day. Most figures below are given in that form.

## 2. Data and method

**The hours.** The hours of paid work come from [EXIOBASE 3](https://www.exiobase.eu/), a table of the world economy for 2022. The table divides the world into 49 regions and each region's output into 200 products. For each product in each region it records the hours of work that made it and the amounts bought from every other product and region. With those two records, the hours behind a finished thing can be added up along its whole chain of suppliers. The hours behind a shirt are the hours in the sewing factory, plus the hours in the cloth mill, on the cotton farm and in the lorries between them. An hour counts as one hour wherever it was worked.

**Paid leave.** The table counts each worker's usual week for 52 weeks, so it counts paid holidays as work. This paper takes them out. For each of the 44 countries that the table names, the table's hours are set to the hours of the national accounts: the hours a worker a year, from the [Penn World Table](https://ourworldindata.org/grapher/annual-working-hours-per-worker?tab=table&time=2022), × the number of workers that the national accounts count, from [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a10_e/default/table?lang=en) and the OECD. Germany shows the step. The table has 75.7 billion hours. The national accounts give 1,340 hours a worker and 45.6 million workers, which is 61.1 billion hours. The world total falls from 7,625 to 7,344 billion hours. A second source, the [OECD](https://www.oecd.org/en/data/indicators/hours-worked.html), is within 3% of the Penn World Table for 36 countries. For Mexico the two sources are 27% apart, and this paper uses the OECD figure.

**The physical amounts.** Food comes from the [food balance sheets](https://www.fao.org/faostat/en/#data/FBS) of the Food and Agriculture Organization of the United Nations (FAO) for 2022, which follow every crop from the field to its use. The other amounts come from United Nations agencies and national statistics offices. Each source is linked where its figure appears.

**The need.** Each need comes from a published standard, and the standards are of different kinds. The need for food is an average energy requirement. The need for water is a service level of the World Health Organization (WHO). The need for health care is a staffing threshold. The needs for energy, materials and floor area come from decent-life studies.

**What "a decent life" means here.** The term belongs to those studies, and this paper uses it only as they define it. A decent-life study first lists the material things that a person must have for well-being. Then it models the energy or the material that those things take. The energy study, [Kikstra and others 2021](https://iopscience.iop.org/article/10.1088/1748-9326/ac1c27), counts the things in this table.

| Part of a decent life | What the study counts |
|---|---|
| Food | Enough calories, by the FAO's minimum requirement for each country. A clean cook stove and a refrigerator |
| Shelter | A durable home with enough space, equipment to heat and cool it, and clothing |
| Water and sanitation | Water and a toilet, for hygiene |
| Health and education | Health care. Schooling at the level of countries where at least 95% of children finish primary school and at least 90% finish lower secondary school |
| Communication | A mobile telephone and a television in each household |
| Travel | 23.4 kilometres of motorised travel a day for each person, about 8,500 a year. That is the average for daily life in Japan |

The study of materials and floor area uses a list of the same kind, with 15 square metres of home floor for each person and 8,000 kilometres of travel a year ([University of Freiburg, on Vélez-Henao and Pauliuk 2023](https://kommunikation.uni-freiburg.de/pm-en/press-releases-2023/raw-material-requirements-for-reducing-global-poverty-calculated-for-the-first-time)). For comparison, living space in Germany is 49 square metres a person.

So a decent life in these studies is a minimum that the authors chose. It is not an average life in a rich country, and it is not a rule of Aequitas. The amount it takes also differs by place: the energy study finds a difference of up to four times between countries, from climate, cities, diet and transport.

**Unpaid work.** The hours of unpaid care and housework come from national time-use surveys, in which people record what they do in a day. The United Nations collects the surveys and [Our World in Data](https://ourworldindata.org/grapher/time-spend-in-domestic-work-female-vs-male?tab=table) publishes them.

**"For each person" and "for each adult".** A figure for each person is a total divided by all the people of a place, with children and old people included. A figure for each adult is a total divided by the people aged 15 and over. Every figure is an average and describes no one person's life.

**How sure the figures are.** A figure in this paper was either measured in this study from a table that was read whole, or read on the page of its source or of a named report of that source. Two figures are weaker, because the study saw them only in a summary. They are the average food need of 2,353 kilocalories and the share of building floor that is homes. The text says so where each one is used. Some websites refuse automatic readers. Where that happened, the paper uses a secondary page and names it.

## 3. Results

### 3.1 The world's working day

Spread over every person alive, the world's paid work is 2 hours 33 minutes a day. The figure is small beside a working day because babies, schoolchildren and old people are in the count. For each person in work it is 41 hours a week.

The table shows where those 153 minutes go. Each line is the paid work behind what one average person gets in a day, with the work of all suppliers included.

| Paid work behind | Minutes a day, for each person |
|---|--:|
| Food | 37 |
| Buildings and construction | 26 |
| Transport | 19 |
| Education | 8 |
| Health and social work | 8 |
| Hotels and restaurants | 6 |
| Clothing | 6 |
| Materials | 6 |
| Energy | 3 |
| Water and sanitation | under 1 |
| **The ten essentials** | **2 hours** |
| Public administration and defence | 11 |
| Household goods, machines and electronics | 9 |
| Recreation and other services | 6 |
| Finance and business services | 4 |
| Communication | 3 |
| **Everything else** | **33 minutes** |
| **All paid work** | **2 hours 33 minutes** |

The lines are rounded, so they add to a minute less than the totals.

Food takes the most work. Buildings come second and transport third, and these three together have 82 of the 153 minutes. The ten essentials have almost four fifths of all paid work behind them.

### 3.2 Food

For each person, the world's fields grow crops with 5,434 kilocalories of food energy every day. An average person needs 2,353. So the crops hold 2.3 times the energy that people need. The need is the average requirement in [Berners-Lee and others 2018](https://eprints.lancs.ac.uk/id/eprint/126752). This study read it in a [news report](https://www.anthropocenemagazine.org/2018/07/we-can-feed-the-world-if-we-reclaim-our-crops-from-livestock/) and has not checked it in the paper itself, because the publisher's website refused. A second study, which was read, uses 2,342 ([Alexander and others 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5437836)).

The FAO food balance sheets show where the crop energy goes.

| Where the crop energy goes | Kilocalories a person a day | Share of the crops |
|---|--:|--:|
| Eaten by people as plant food | 2,468 | 45% |
| Fed to animals | 1,494 | 27% |
| Fuel and industry | 726 | 13% |
| By-products of mills and presses, mostly animal feed | 406 | 7% |
| Lost between the field and the shop | 268 | 5% |
| Seed | 127 | 2% |

The animals give back 652 kilocalories as animal products. At the shop there are 3,003 kilocalories of plant and animal food for each person each day. That is 650 more than the need, which is more than a quarter of a day's food.

The 650 kilocalories do not reach everybody. About 673 million people, 1 person in 12, went hungry in 2024. About 2.3 billion, more than 1 in 4, had limits on their access to adequate food during part of the year ([WHO and four other United Nations agencies, 2025](https://www.who.int/news/item/28-07-2025-global-hunger-declines-but-rises-in-africa-and-western-asia-un-report)).

Food has 37 minutes of the day's paid work behind it, and restaurants have 6 more. About 7 of the 37 minutes are behind the 650 kilocalories above the need.

Part of the food above the need is thrown away, and part is eaten. Shops, restaurants and homes throw away 1.05 billion tonnes of food a year. That is 360 grams for each person each day, and 19% of the food that reaches them. Homes alone throw away 79 kilograms a person a year ([UN News, on the UNEP Food Waste Index Report 2024](https://news.un.org/en/story/2024/03/1148036)). Before the shop, 13.3% of the food produced is lost ([FAO](https://www.fao.org/statistics/highlights-archive/highlights-detail/on-the-international-day-of-awareness-of-food-loss-and-waste--learn-how-fao-is-leveraging-data-to-save-food-and-advance-the-2030-agenda/en)). One study splits the food energy above the need, for 2011: consumers threw away 47% of it and ate 53% of it (Alexander and others 2017, linked above).

The work to grow food differs greatly with the method. Growing one person's food energy for a year takes 3 hours of work in Canada and 186 hours in Africa outside South Africa. Food is 56 minutes of the day for a person in India and 26 minutes for a person in Germany. The person in India does not get more food. The farms that feed that person use few machines.

### 3.3 Housing

The world has 34 square metres of building floor for each person ([United Nations Environment Programme, press release](https://www.eco-business.com/press-releases/climate-action-key-to-affordable-housing-but-buildings-decarbonisation-stalls/)). That counts every kind of building: homes, offices, shops and schools. About 26 of the 34 square metres are homes. The 26 rests on a share for homes of 77%, which this study saw only in a summary.

One decent-life study uses 15 square metres of home floor for each person, which is a home of 60 square metres for four people ([University of Freiburg, on Vélez-Henao and Pauliuk 2023](https://kommunikation.uni-freiburg.de/pm-en/press-releases-2023/raw-material-requirements-for-reducing-global-poverty-calculated-for-the-first-time)). Living space in Germany is 49 square metres a person ([Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/09/PD25_336_31231.html)).

About 3.4 billion people, 4 in 10, have inadequate housing of some kind. 1.13 billion people, 1 in 7, live in informal settlements ([Habitat for Humanity, on the UN-Habitat World Cities Report 2026](https://www.habitat.org/2026-world-cities-report-5-takeaways)). 300 million have no shelter ([UN News](https://news.un.org/en/story/2025/05/1163851)).

The same report counts a shortage of 269 million homes. At 60 square metres each, that is 16.1 billion square metres. The world builds 12.7 million square metres of floor every day, which is 4.6 billion a year. So the whole shortage equals 3.5 years of the world's present building, if every new square metre went to it.

Many homes stand empty in the same years.

| Place | Empty homes | Source |
|---|---|---|
| China, cities, 2020 | 22%, more than 1 in 5 (a model, not a count) | [IIASA](https://pure.iiasa.ac.at/21736) |
| Japan, 2023 | 13.8%, 1 in 7 | [nippon.com](https://nippon.com/en/japan-data/h01987) |
| United States, 2020 | 9.7%, 1 in 10 | [US Census](https://www.census.gov/library/stories/2023/05/vacant-seasonal-housing.html) |
| Germany, 2022 | 4.3%, 1 in 23 | [Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/Zensus2022-Pressemitteilungen/PM_zenus2022_46.html) |

Building is the second largest line of the working day, with 26 minutes for each person in the world. It is 49 minutes in China, 36 in Japan and 24 in Germany. China and Japan put the most work into building for each person, and they have the largest shares of empty homes in the table. The building work and the empty homes are mostly in places that are not short of homes.

### 3.4 Water and sanitation

People take about 1,370 litres of fresh water from rivers, lakes and wells for each person each day ([FAO](https://openknowledge.fao.org/server/api/core/bitstreams/bc8810ae-2a13-4cfe-b019-339158c7e608/content/src/html/chapter-1-3.html)). Farms take about 990 of those litres, industry about 205, and towns and services about 178 ([UN News, on the FAO's AQUASTAT figures](https://news.un.org/en/story/2025/12/1166582)).

The need at home is far smaller. The WHO gives service levels in litres for each person each day ([WHO, 2021](https://www.who.int/docs/default-source/wash-documents/wash/infographic-domestic-water-quantity.pdf)). A village pump with 20 litres leaves a high concern for health. A tap at the home with 50 litres leaves a medium concern. Several taps with 100 litres or more leave a low concern. A person in Germany uses 126 litres a day at home ([German Environment Agency](https://www.umweltbundesamt.de/en/node/11076)).

So the towns of the world already take more water for each person than the best WHO level. Yet 2.1 billion people, 1 in 4, have no safely managed drinking water, and 1.8 billion have no water at home ([WHO, 2025](https://www.who.int/news/item/26-08-2025-1-in-4-people-globally-still-lack-access-to-safe-drinking-water---who--unicef)). In 7 of 10 such households the women and girls fetch the water ([UNICEF](https://www.unicef.org/press-releases/women-and-girls-bear-brunt-water-and-sanitation-crisis-new-unicef-who-report)). UNICEF puts that work at 200 million hours a day ([UNICEF, 2016](https://www.unicef.org/press-releases/unicef-collecting-water-often-colossal-waste-time-women-and-girls)); its page names no source for the figure.

Town pipes lose 30% of the water that enters them ([The Source, on Liemberger and Wyatt 2019](https://thesourcemagazine.org/bursting-at-the-seams-new-study-highlights-the-realities-of-water-loss/)). That loss is 43 litres a day for each person on Earth, more than twice the 20 litres of a village pump.

Sanitation follows the same pattern. 3.4 billion people, 4 in 10, have no safely managed sanitation, which is a toilet whose waste is safely treated. 354 million have no toilet at all (the WHO page above). Households make 114 litres of wastewater for each person each day. 64 of those litres are safely treated and 50 are not ([United Nations, Sustainable Development Goals Report 2025](https://unstats.un.org/sdgs/report/2025/Goal-06/)).

The hours table gives water and sanitation less than 1 minute of the working day. That is too low. The table has about 350,000 full-time workers in water supply for the whole world, and the European Union alone has 407,200 (Eurostat, in the [evidence tables](Data_essentials-evidence-tables.md)). Most water work is probably filed under construction and public administration. The work of fetching water is unpaid and is in no table.

### 3.5 Clothing

The world made 132 million tonnes of fibre in 2024, which is 16.5 kilograms for each person ([Apparel Resources, on the Textile Exchange report](https://apparelresources.com/business-news/manufacturing/global-fibre-output-grows-6-5-2024-synthetics-widening-lead-textile-exchange/)). In 1975 it made 8.3 kilograms for each person ([Good On You, citing Textile Exchange](https://goodonyou.eco/clothing-production-volume-misinformation/)). No published standard says how many kilograms a person needs.

The European Union shows where the fibre goes. A person there buys 19 kilograms of clothing, household textiles and shoes a year, and throws away 16 ([European Environment Agency](https://www.eea.europa.eu/en/analysis/publications/circularity-of-the-eu-textiles-value-chain-in-numbers/)). For each 6 kilograms that come in, 5 go out in the same year. Almost all of what is bought replaces something that was thrown away. Between 4% and 9% of the textile products put on the EU market are destroyed before anybody uses them (the same agency, in the [evidence tables](Data_essentials-evidence-tables.md)).

The textiles that one person in the EU gets in a year have 79 hours of paid work behind them, which is 13 minutes a day. If the hours go with the kilograms, 67 of the 79 hours replace textiles thrown away in the same year. For a person in Germany the work is 19 minutes a day. The world average is 6 minutes, and in Africa outside South Africa it is 2.

### 3.6 Medical care and education

The WHO's threshold for essential health services is 4.45 doctors, nurses and midwives for each 1,000 people ([Lancet, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9168805)). That is one for each 225 people. The table shows how many people there are for each doctor, nurse or midwife ([World Bank data](https://api.worldbank.org/v2/country/USA;DEU;IND;NGA;ETH;WLD/indicator/SH.MED.PHYS.ZS?format=json&date=2015:2024&per_page=200)).

| Place | People for each doctor, nurse or midwife |
|---|--:|
| Germany | 60 |
| United States | 59 |
| World | 173 |
| The WHO threshold | 225 |
| India | 410 |
| Nigeria | 493 |
| Ethiopia | 735 |

The world average is better than the threshold. The workers are unevenly placed: 78% of the world's nurses work in countries with 49% of its people ([WHO](https://www.who.int/news/item/11-05-2025-nursing-workforce-grows--but-inequities-threaten-global-health-goals)). About 4.6 billion people, almost 6 in 10, are not covered by essential health services ([WHO and World Bank, 2025](https://www.who.int/news/item/06-12-2025-most-countries-make-progress-towards-universal-health-coverage-but-major-challenges-remain-who-world-bank-report-finds)). The WHO counts a shortage of 11 million health workers by 2030 ([WHO](https://www.who.int/health-topics/health-workforce)).

The working day shows the same spread. A person in the United States has 36 minutes of paid health and social work behind them each day. A person in Germany has 20 minutes, and a person in India has 2.5.

Schools are counted in pupils for each primary teacher ([World Bank data](https://api.worldbank.org/v2/country/SSF;ECS;EUU;LIC;LMC;UMC;HIC/indicator/SE.PRM.ENRL.TC.ZS?format=json&date=2019:2024&per_page=200)). A teacher in the European Union has 12 pupils. The world average is 23. In sub-Saharan Africa a teacher has 39 pupils, and in Ethiopia 47. The world needs 44 million more primary and secondary teachers by 2030 ([UN News, on the UNESCO teachers report](https://news.un.org/en/story/2024/02/1147067)). 272 million children and young people are out of school, and 754 million adults, 1 in 8, cannot read ([United Nations, Sustainable Development Goals Report 2025](https://unstats.un.org/sdgs/report/2025/Goal-04/)).

The two gaps together are 55 million workers. The world has 3,430 million people in work. So the missing teachers and health workers are 1 worker in 62.

### 3.7 Energy and materials

Energy is given here in kilowatt-hours. One kilowatt-hour is the energy that a 1,000-watt heater uses in one hour.

The world's energy supply is 56 kilowatt-hours a day for each person ([Our World in Data, from the Energy Institute](https://ourworldindata.org/grapher/energy-mix?tab=table&time=latest&country=~OWID_WRL&tableFilter=selection&source=total&metric=total)). Germany has 91, the United States 205 and India 21. Energy supply is counted before power plants and engines lose heat. The energy that reaches the plug and the pump is called final energy, and it is smaller. In 2019 it was 69% of the supply.

One decent-life study finds that 156 exajoules of final energy a year are enough for everybody ([Kikstra and others 2021](https://iopscience.iop.org/article/10.1088/1748-9326/ac1c27)). An exajoule is 278 billion kilowatt-hours, so 156 exajoules are 15 kilowatt-hours a day for each person. The world used 418 exajoules of final energy in 2019, which is about 40 kilowatt-hours a day for each person ([Wikipedia](https://en.wikipedia.org/wiki/World_energy_supply_and_consumption), citing the International Energy Agency). The decent-life need is 37% of that. Earlier studies with similar lists found a need of 13 to 40 gigajoules a person a year, which is 10 to 30 kilowatt-hours a day.

A large part of the supply does no useful work. In the United States in 2024, 66 of each 100 units of energy left as waste heat ([Lawrence Livermore National Laboratory](https://flowcharts.llnl.gov/sites/flowcharts/files/2026-08/energy-2024-united-states.png)). The laboratory assumes the efficiency of each end use and does not measure it.

666 million people, 1 in 12, have no electricity. About 2.1 billion, 1 in 4, cook with polluting fuels ([WHO and partner agencies, 2025](https://www.who.int/news/item/25-06-2025-energy-access-has-improved--yet-international-financial-support-still-needed-to-boost-progress-and-address-disparities)).

Materials are everything that is mined, quarried, pumped, cut or harvested. The world takes 39 kilograms for each person each day, up from 23 in 1970 ([United Nations Environment Programme](https://www.unep.org/news-and-stories/press-release/rich-countries-use-six-times-more-resources-generate-10-times)). The Freiburg decent-life study sets the need at about 6 tonnes a person a year, which is 16 kilograms a day. The same study puts Germany at 197 kilograms a day and the United States at 233. Nearly half of all material goes into buildings and construction. 6.9% of the materials that enter the economy are recycled ones ([Circularity Gap Report](https://circularity-gap.world/)).

Energy and materials are small in work. Energy has 3 minutes of the working day behind it, and materials have 6. The mining of all ores, stone and minerals takes about 4 seconds.

### 3.8 Transport

No published standard sets how much travel a person needs. The figures that exist show how much of the vehicle stock is in use.

| Measure | Figure | Source |
|---|---|---|
| Time that a car or van in England is driven | 4%, about 1 hour a day | [RAC Foundation](https://www.racfoundation.org/research/mobility/still-standing-still) |
| People in a United States household vehicle on a trip | 1.5 | [US Department of Energy](https://www.energy.gov/cmei/vehicles/articles/fotw-1333-march-11-2024-2022-average-number-occupants-trip-household) |
| Kilometres that European Union lorries drive empty | 1 in 5 | [Eurostat](https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20211210-1) |
| Airline seats filled | 83.5% | [IATA](https://www.iata.org/en/pressroom/2025-releases/2025-01-30-01/) |

The world made 92.7 million vehicles in 2024, one for each 86 people ([OICA](https://oica.net/?p=17386)). About 1.4 billion motor vehicles were in use in 2019, one for each 6 people ([Wikipedia](https://en.wikipedia.org/wiki/Motor_vehicle), citing the publisher Ward's). Transport has 19 minutes of the working day behind it. Those minutes hold the people who drive and run the services, the people who make the vehicles, and the people who sell and repair them.

### 3.9 Who gets the work

The work behind what a person gets is not all done where the person lives. Goods cross borders, and the hours of work cross inside them. The table sets the paid work behind what one person gets beside the paid work that is done in the same place, for each person each day.

| Place | Work behind what one person gets | Work done in the place, for each person | Gets, for each hour worked | Share of it worked outside the place |
|---|--:|--:|--:|--:|
| Germany | 3 h 45 min | 2 h 00 min | 1.88 | 62% |
| European Union | 3 h 27 min | 2 h 03 min | 1.68 | 51% |
| United States | 4 h 15 min | 2 h 18 min | 1.85 | 51% |
| Japan | 3 h 50 min | 2 h 29 min | 1.55 | 43% |
| China | 3 h 07 min | 3 h 19 min | 0.94 | 12% |
| India | 2 h 11 min | 2 h 32 min | 0.86 | 5% |
| Africa outside South Africa | 1 h 57 min | 2 h 12 min | 0.88 | 5% |
| World | 2 h 33 min | 2 h 33 min | 1.00 | |

Germany works 2 hours a day for each of its people and gets 3 hours 45 minutes. About three fifths of the work behind what a person in Germany gets is done outside Germany. India works 2 hours 32 minutes for each person and gets 2 hours 11 minutes.

The single lines of the day differ as much as the totals. Household goods and electronics have 38 minutes of work behind them for a person in the United States, 20 for a person in Germany and 2 for a person in Africa outside South Africa.

The table counts an hour as an hour. An hour does not make the same amount everywhere. One hour on a farm with a tractor grows far more than one hour without.

### 3.10 Work that nobody is paid for

Cooking, cleaning, laundry, shopping, and the care of children and of people who are sick or old are work. Nobody is paid for most of it, so it is in none of the figures above. Time-use surveys count it.

In ten large countries with 53% of the world's adults, an adult does 2 hours 48 minutes of unpaid work a day. The same adults do 3 hours 27 minutes of paid work a day. Unpaid work is about four fifths the size of paid work there.

| Country | Unpaid work, each adult each day | Paid work, each adult each day | Women, unpaid | Men, unpaid |
|---|--:|--:|--:|--:|
| Germany | 3 h 09 min | 2 h 18 min | 3 h 46 min | 2 h 32 min |
| United Kingdom | 3 h 23 min | 2 h 26 min | 3 h 50 min | 2 h 56 min |
| United States | 3 h 04 min | 2 h 47 min | 3 h 42 min | 2 h 25 min |
| Japan | 2 h 13 min | 2 h 49 min | 3 h 32 min | 54 min |
| China | 2 h 33 min | 3 h 59 min | 3 h 41 min | 1 h 25 min |
| India | 3 h 02 min | 3 h 21 min | 5 h 22 min | 42 min |
| **Ten countries together** | **2 h 48 min** | **3 h 27 min** | | |

The other four countries are Brazil, Mexico, Russia and Turkey. In Germany and the United Kingdom an adult does almost an hour more unpaid work than paid work each day. In the United States the difference is 17 minutes. Women do most of the unpaid work in every country counted. Their share runs from 57% in the United Kingdom to 88% in India.

The United States survey splits the work by task ([US Bureau of Labor Statistics](https://www.bls.gov/news.release/atus.t01.htm)). An adult there spends 43 minutes a day cooking and cleaning up after meals. All the paid work behind the food and the restaurant meals of the United States comes to 35 minutes a day for each adult. An adult spends 22 minutes a day on the care of children at home, and the paid work behind education comes to 15 minutes.

No count for the whole world exists. The International Labour Organization gives 16.4 billion hours of unpaid care work a day for 64 countries with two thirds of the world's working-age people ([ILO, 2018](https://www.ilo.org/resource/news/ilo-calls-urgent-action-prevent-looming-global-care-crisis)).

## 4. Discussion

**The amounts made are above the amounts needed.** The crops hold 2.3 times the food energy that people need. The world's final energy is more than twice the amount in the decent-life study. The material taken is 39 kilograms a person a day against a need of 16. Home floor is about 26 square metres a person against 15. The food figure was measured in this study. The other three set a world total beside one model study each.

**Billions of people are below the need.** 1 person in 12 goes hungry and 1 in 12 has no electricity. 1 in 4 has no safe drinking water. 4 in 10 have inadequate housing and 4 in 10 have no safe toilet. Almost 6 in 10 are not covered by essential health services.

**The gaps that are counted in workers are small.** The world lacks 44 million teachers and 11 million health workers, which is 1 worker in 62. At a full-time year of 2,000 hours, 55 million workers do 110 billion hours. The food that reaches a shop above the need has 323 billion hours behind it, three times as much. The comparison is one of size. An hour on a farm does not turn into an hour of a trained nurse.

**The surplus and the shortage are in different places.** The most building work and the most empty homes are in countries that are not short of homes. Four fifths of the nurses work where half of the people live. The rich regions get one and a half to two times the work that they do, and about half of it is done elsewhere. World totals show that enough is made. They do not show how it could reach the people who lack it.

**Paid work is a little more than half of all work.** In the ten countries with time-use surveys, 45 of each 100 hours of work are unpaid. A count of the work behind the essentials that leaves out cooking, cleaning and care leaves out almost half of the work.

## 5. Limits

- **There is no single figure for the hours that the essentials need.** The hours for the same output differ by a factor of 60 between regions. A total needs a choice of method, and the methods with few hours need machines, fuel and land.
- **"Above the need" is not "thrown away".** This study's own count does not separate food that is thrown away from food that is eaten beyond the need. The split of 47% and 53% comes from one study for 2011.
- **"A decent life" is a minimum that the studies chose.** Section 2 lists what is in it. A reader who sets the line higher will find a smaller surplus. Studies with similar lists differ by a factor of three in the energy they find.
- **The needs are of different kinds.** An average requirement, a staffing threshold and a model study are not the same kind of standard. The energy, material and floor needs each rest on one study.
- **The hours table has known faults.** Farm hours in the United States are about 4 times too low. Fishing hours are at least 2 times too high. Water supply hours are far too low. All construction is one line, so homes cannot be separated from offices, roads and factories.
- **The national-accounts hours are not made for comparing countries.** The OECD says that its hours figures are for comparing years, and that they are unsuitable for comparing the level between countries in one year, because the sources and methods differ. The paid-leave step compares levels between countries.
- **The count of workers.** The step uses the number of workers that the national accounts count. A first version used the table's own count, and took too much out for most European countries. Two official sources also differ on the hours a worker for some countries: Sweden 1,436 at the OECD and 1,584 at Eurostat.
- **The paid-leave step uses one factor for a whole country.** Five groups of countries have no single national-accounts figure and keep the table's hours. They hold 2,542 of the 7,344 billion hours. Mexico's hours a worker come from the OECD, because the Penn World Table figure for Mexico is 27% below it. Seven large countries, with China and India among them, have one source only.
- **The years differ.** The hours are for 2022. The other figures are for years from 2015 to 2025.
- **Two figures were seen only in a summary:** the food need of 2,353 kilocalories and the 77% share of floor that is homes.
- **Transport has no world totals.** World travel distance and the number of vehicles in use were not found on a page that could be read.
- **Unpaid work is counted for ten countries.** The surveys are from different years and do not all count the same tasks. Care that is given while a person does something else is often not counted.
- **An hour is not the same amount of product everywhere.** The tables count hours and not product.
- **Every figure is an average.** A place with a high average still has people below the need.

## 6. Conclusion

The world does about two and a half hours of paid work a day for each person, and about two of those hours are behind the essentials of life. Where an essential can be measured against a need, the world makes about twice the need. The people who go without are mostly not in the places where the surplus is. The teachers and health workers that the world lacks are 1 in 62 of its workers. Almost as much work again is done unpaid at home, and women do most of it.

The study does not yet give one figure for the hours that a decent life for everybody would take. That figure depends on the method of production, and the hours for the same output differ by a factor of 60 between regions.

## Sources

Each source is linked in the text where its figure appears. The complete list is in the full record: [Report: the essentials of life](Report_essentials-produced-needed-lost.md), with [Data: the work behind essentials](Data_essentials-labour-by-category.md) and [Data: evidence tables](Data_essentials-evidence-tables.md).
