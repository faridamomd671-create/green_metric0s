<div align="center">

<img src="assets/banner.png" alt="Green Metrics banner" width="100%"/>

### Interactive energy intelligence for Egypt — renewables, fossil dependence and carbon intensity

![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-T--SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Data](https://img.shields.io/badge/Data-Our_World_in_Data-C8F542?style=for-the-badge&labelColor=161915)
![Status](https://img.shields.io/badge/Status-In_Progress-orange?style=for-the-badge)

</div>

---

## 🎯 Project Context

> Energy & Sustainability Analytics for a **Digital Egypt** initiative project

**Green Metrics** turns the Our World in Data (OWID) energy dataset into a decision-ready view of Egypt's electricity system. It tracks how fast renewables are growing, how dependent the grid still is on fossil fuels, how clean each kWh is, and how far Egypt is from its **2030 target of 42% renewables** — benchmarked against regional peers.

The same analysis is delivered three ways: an interactive **Power BI** report, a reproducible **Python** script, and a **T-SQL** query pack.

## 📊 Key Findings (Egypt, 2024)

| Metric | Value | Reading |
|---|---:|---|
| Total primary energy | **1,126 TWh** | Up ~2.8% vs 2023 |
| Renewables share of electricity | **11.6%** | Up ~0.3 pt vs 2023 |
| Fossil share of electricity | **88.4%** | Still the dominant source |
| Carbon intensity | **572 gCO₂/kWh** | Down ~0.4% vs 2023 |
| Progress to 2030 target | **~28%** | 11.6% reached of the 42% goal |

<div align="center">
<img src="dashboard/preview_powerbi.png" alt="Power BI dashboard - Overview page" width="100%"/>
<br/><sub>Power BI · Overview page</sub>
</div>

## 🧭 Dashboard Pages

| Page | Focus |
|---|---|
| **Overview** | Headline KPIs, key metrics, renewables by year, energy mix, peer comparison |
| **Egypt Overview** | Fossil vs renewable share by year, greenhouse-gas trend, renewable electricity mix, map and renewable progress |
| **Egypt Energy Mix** | Renewable electricity by source (solar, wind, hydro), target gauge, hydropower trend, emissions waterfall |
| **Egypt Emissions** | Carbon intensity and greenhouse-gas emissions trends, with a gauge |

<details open>
<summary><b>Egypt Overview</b></summary>
<img src="dashboard/page2_egypt_overview.png" alt="Egypt Overview page" width="100%"/>
</details>

<details>
<summary><b>Egypt Energy Mix</b></summary>
<img src="dashboard/page3_egypt_energy_mix.png" alt="Egypt Energy Mix page" width="100%"/>
</details>

<details>
<summary><b>Egypt Emissions</b></summary>
<img src="dashboard/page4_egypt_emissions.png" alt="Egypt Emissions page" width="100%"/>
</details>

## 🌍 Peer Benchmark

Egypt is compared with **Morocco, Saudi Arabia, Algeria, South Africa** and the **World** average on renewables share of electricity.

## 🧱 Data Model

| Table | Role |
|---|---|
| `Fact_Energy` | OWID energy metrics by country and year (2000–2024) |
| `Dim_Entity` | Countries and aggregates |
| `Dim_Year` | Year dimension and slicer |
| `Targets` | 2030 renewables target (42%) |
| `Energy Mix` | Fossil vs renewables labels for the donut |
| `All Measures` | KPI, trend and colour measures |

**Core measures** (DAX → SQL → pandas): Total Primary Energy, Renewables Share, Fossil Share, Carbon Intensity, YoY Energy Growth, Renewables Change, Carbon Change, Target Progress, Country Rank.

## 📁 Repository Structure

```text
green_metric0s/
├── Green_Metrics.pbix                  # Power BI report
├── assets/                             # banner and images
├── dashboard/                          # previews
├── analysis/
│   ├── green_metrics.py                # Python dashboard (pandas + matplotlib)
│   ├── green_metrics_sqlserver.sql     # T-SQL: create DB, load CSV, queries
│   ├── green_metrics_sqlite_postgres.sql
│   └── data/                           # fact_energy.csv, targets.csv
└── green-metrics-egypt/
    ├── documentation/                  # project documentation (.docx, .pdf)
    ├── infographic/                    # infographic (.pptx, .pdf)
    ├── presentation/                   # presentation (.pptx, .pdf)
    └── source/                         # OWID data, DAX measures, Power Query
```

## 🚀 Getting Started

**Power BI** — open `Green_Metrics.pbix` in Power BI Desktop.

**Python**
```bash
pip install pandas matplotlib
cd analysis
python green_metrics.py --country Egypt --year 2024
```

**SQL Server (SSMS)**
1. Copy `analysis/data/` to `C:\Temp\green_metrics\data`
2. Open `analysis/green_metrics_sqlserver.sql`
3. Run the **SETUP** section once, then the **QUERIES** section

## 🛣️ Roadmap

- [x] Data model and DAX measures
- [x] Power BI dashboard with sidebar navigation
- [x] Python and SQL Server versions
- [ ] Governorate-level electricity consumption (replace placeholder heatmap data)
- [ ] Dynamic insight text driven by the selected year

## 📚 Data Source

[Our World in Data — Energy dataset](https://github.com/owid/energy-data), which includes Energy Institute Statistical Review data.

---

<div align="center">

**Built by Farida** · AI Student, Faculty of Computers and Artificial Intelligence, Sphinx University

</div>
