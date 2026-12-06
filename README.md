![Green Metrics banner](banner.jpeg)

# Green Metrics: Energy Consumption and Carbon Emissions Analysis

### Interactive energy intelligence for Egypt: renewables, fossil dependence and carbon intensity

![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white) ![SQL Server](https://img.shields.io/badge/SQL_Server-T--SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white) ![Data](https://img.shields.io/badge/Data-Our_World_in_Data-C8F542?style=for-the-badge&labelColor=161915) ![Status](https://img.shields.io/badge/Status-Submitted-2EA043?style=for-the-badge)

**DEPI | Digital Egypt Pioneers Initiative, Round 5** | Track: Junior Data Analysis

---

## Project context

Energy and sustainability analytics for a **Digital Egypt** initiative project.

Green Metrics turns the Our World in Data (OWID) energy dataset into a decision-ready view of Egypt's electricity system. It tracks how fast renewables are growing, how dependent the grid still is on fossil fuels, how clean each kWh is, and how far Egypt is from its **2030 target of 42% of electricity from renewables** (set in Egypt's second updated NDC, June 2023), compared with regional peers.

The same analysis is delivered three ways: an interactive **Power BI** report, a reproducible **Python** script and a **SQL** query file.

## Key findings (Egypt, 2024)

| Metric | Value | Reading |
| --- | --- | --- |
| Total primary energy | **1,126 TWh** | Up about 2.8% vs 2023 |
| Renewables share of electricity | **11.6%** | Up about 0.3 pt vs 2023 |
| Fossil share of electricity | **88.4%** | Still the dominant source |
| Carbon intensity | **572 gCO2/kWh** | Down about 0.4% vs 2023 |
| Progress to the 42% target | **about 28%** | 11.6% reached of the 42% goal |

**Long-run trend.** The renewables share of electricity was **19.4% in 2000** and **11.6% in 2024**, while primary energy roughly doubled (569 TWh to 1,126 TWh). The share has moved away from the target, not toward it.

**Validation.** The 2024 renewables share is consistent with the roughly 11% reported for Egypt by Climate Action Tracker.

[![Power BI dashboard, Overview page](preview_powerbi.png)](preview_powerbi.png)

## Dashboard pages

| Page | Focus |
| --- | --- |
| **Overview** | Headline KPIs, key metrics, renewables by year, energy mix, peer comparison |
| **Egypt Overview** | Headline KPIs, renewables share by year, energy mix, share by country and year, peer comparison |
| **Egypt Energy Mix** | Renewable electricity by source (solar, wind, hydro) |
| **Egypt Emissions** | Carbon intensity and greenhouse-gas emission trends |

| Egypt Overview | Egypt Energy Mix | Egypt Emissions |
| --- | --- | --- |
| [![Egypt Overview](page2_egypt_overview.png)](page2_egypt_overview.png) | [![Egypt Energy Mix](page3_egypt_energy_mix.png)](page3_egypt_energy_mix.png) | [![Egypt Emissions](page4_egypt_emissions.png)](page4_egypt_emissions.png) |

## Peer benchmark

Egypt is compared with **Morocco, Saudi Arabia, Algeria, South Africa** and the **World** average on the renewables share of electricity.

## Recommendations

These follow from the numbers above. The analysis is descriptive: it shows what happened, not why.

1. **Accelerate new renewable capacity.** Reaching 42% by 2030 needs roughly **5 percentage points of gain per year** (30.4 points over six years). Since 2000 the share has changed by about **-0.3 points per year**.
2. **Grow renewables faster than demand.** A share only rises when renewable generation grows faster than total electricity. Primary energy grew 2.76% in 2024 and has roughly doubled since 2000.
3. **Let solar and wind carry the growth.** The share fell while demand doubled, so new capacity has to outpace demand first.
4. **Track the gap every year.** Use the Gap to Target and Target Progress measures as a yearly scorecard so delays show up early.
5. **Cut carbon intensity in parallel.** Carbon intensity rose about 9% since 2000 (525.6 to 571.9 gCO2/kWh), so new renewables should replace fossil generation, not only cover new demand.

## Data model (star schema)

| Table | Role |
| --- | --- |
| `Fact_Energy` | OWID energy metrics by country and year (2000 to 2024) |
| `Dim_Entity` | Countries and aggregates, with `Entity_Type` (Country/Territory or Aggregate) |
| `Dim_Year` | Year dimension and slicer |
| `Targets` | 2030 renewables target (42) |
| `Energy Mix` | Fossil vs renewables labels for the donut |
| `All Measures` | KPI and trend measures |

All measures are listed in [`green-metrics-egypt/source/DAX_Measures.txt`](green-metrics-egypt/source/DAX_Measures.txt) and the Power Query (M) steps in [`green-metrics-egypt/source/Power_Query.txt`](green-metrics-egypt/source/Power_Query.txt).

## Deliverables

| Deliverable | Location |
| --- | --- |
| Source code (Power BI report, DAX, Power Query, data) | [`Green_Metrics.pbix`](Green_Metrics.pbix) and [`green-metrics-egypt/source/`](green-metrics-egypt/source/) |
| Presentation | [`green-metrics-egypt/presentation/`](green-metrics-egypt/presentation/) |
| Infographic | [`green-metrics-egypt/infographic/`](green-metrics-egypt/infographic/) |
| Project documentation | [`green-metrics-egypt/documentation/`](green-metrics-egypt/documentation/) |
| Python and SQL versions | [`green_metrics.py`](green_metrics.py), [`green_metrics.sql`](green_metrics.sql) |

## Repository structure

```
green_metrics/
├── Green_Metrics.pbix              # Power BI report
├── green_metrics.py                # Python analysis (pandas + matplotlib)
├── green_metrics.sql               # SQL queries
├── banner.jpeg
├── preview_powerbi.png             # Overview preview
├── page2_egypt_overview.png
├── page3_egypt_energy_mix.png
├── page4_egypt_emissions.png
└── green-metrics-egypt/
    ├── documentation/              # project documentation (.docx, .pdf)
    ├── infographic/                # infographic (.pptx, .pdf)
    ├── presentation/               # presentation (.pptx, .pdf)
    └── source/                     # OWID data, DAX measures, Power Query
```

## Getting started

**Power BI.** Open `Green_Metrics.pbix` in Power BI Desktop (free). The report opens with the data already loaded.
If you press **Refresh** and see a "file not found" error, point the query to your copy of the CSV: **Transform data**, then **Data source settings**, then **Change Source**, and choose `green-metrics-egypt/source/data/owid-energy-data.csv`.

**Python**

```
pip install pandas matplotlib
python green_metrics.py
```

**SQL.** Open `green_metrics.sql` in your SQL tool and run the queries. The data file is in `green-metrics-egypt/source/data/owid-energy-data.csv`.

## Notes and limitations

- Countries and aggregates (World, continents, income groups) are in the same table. Filter by country, or by `Entity_Type = Country/Territory`, so aggregates are not added to countries.
- Shares are simple averages over the entities in the current filter, so averages across several countries are not weighted by electricity generation.
- Missing values are kept as null, never replaced by zero. GDP is empty for 2023 and 2024, so it is not used in the main indicators.
- The 42% target is the share of electricity **generation** from renewables. Some official statements describe it as a share of installed capacity, so check the wording before comparing it with other sources.
- The latest year can be incomplete for some countries.

## Roadmap

- [x] Data model and DAX measures
- [x] Power BI dashboard with sidebar navigation
- [x] Python and SQL versions
- [ ] Gap to Target card
- [ ] Dynamic insight text driven by the selected year
- [ ] Energy-mix breakdown by every source
- [ ] 2030 forecast line
- [ ] Scheduled data refresh
- [ ] Governorate-level electricity consumption (needs a source with governorate data)

## Data source

[Our World in Data: Energy dataset](https://github.com/owid/energy-data), which includes Energy Institute Statistical Review data. Please cite OWID and its sources when you reuse the data.

---

**Built by Farida Mohammed** as part of the DEPI Round 5 Green Metrics team.
