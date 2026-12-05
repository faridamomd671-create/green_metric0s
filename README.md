<img src="banner.jpeg" alt="Green Metrics banner" width="100%"/>
<div align="center">

### Interactive energy intelligence for Egypt: renewables, fossil dependence and carbon intensity

![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-T--SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Data](https://img.shields.io/badge/Data-Our_World_in_Data-C8F542?style=for-the-badge&labelColor=161915)
![Status](https://img.shields.io/badge/Status-In_Progress-orange?style=for-the-badge)

</div>

---

## 🎯 Project Context

> Energy & Sustainability Analytics for a **Digital Egypt** initiative project

**Green Metrics** turns the Our World in Data (OWID) energy dataset into a decision-ready view of Egypt's electricity system. It tracks how fast renewables are growing, how dependent the grid still is on fossil fuels, how clean each kWh is, and how far Egypt is from the **42% renewables benchmark for 2030** (Egypt's 2023 NDC), compared with regional peers.

The same analysis is delivered three ways: an interactive **Power BI** report, a reproducible **Python** script, and a **SQL** query file.

## 📊 Key Findings (Egypt, 2024)

| Metric | Value | Reading |
|---|---:|---|
| Total primary energy | **1,126 TWh** | Up ~2.8% vs 2023 |
| Renewables share of electricity | **11.6%** | Up ~0.3 pt vs 2023 |
| Fossil share of electricity | **88.4%** | Still the dominant source |
| Carbon intensity | **572 gCO₂/kWh** | Down ~0.4% vs 2023 |
| Progress to the 42% benchmark | **~28%** | 11.6% reached of the 42% goal |

<div align="center">
<img src="preview_powerbi.png" alt="Power BI dashboard - Overview page" width="100%"/>
<br/><sub>Power BI · Overview page</sub>
</div>

## 🧭 Dashboard Pages

| Page | Focus |
|---|---|
| **Overview** | Headline KPIs, key metrics, renewables by year, energy mix, peer comparison |
| **Egypt Overview** | Fossil vs renewable share by year, map and renewable progress |
| **Egypt Energy Mix** | Renewable electricity by source (solar, wind, hydro) |
| **Egypt Emissions** | Carbon intensity and greenhouse-gas emission trends |

<details open>
<summary><b>Egypt Overview</b></summary>
<img src="page2_egypt_overview.png" alt="Egypt Overview page" width="100%"/>
</details>

<details>
<summary><b>Egypt Energy Mix</b></summary>
<img src="page3_egypt_energy_mix.png" alt="Egypt Energy Mix page" width="100%"/>
</details>

<details>
<summary><b>Egypt Emissions</b></summary>
<img src="page4_egypt_emissions.png" alt="Egypt Emissions page" width="100%"/>
</details>

## 🌍 Peer Benchmark

Egypt is compared with **Morocco, Saudi Arabia, Algeria, South Africa** and the **World** average on renewables share of electricity.

## 🧱 Data Model

| Table | Role |
|---|---|
| `Fact_Energy` | OWID energy metrics by country and year (2000 to 2024) |
| `Dim_Entity` | Countries and aggregates |
| `Dim_Year` | Year dimension and slicer |
| `Targets` | 2030 renewables benchmark (42%) |
| `Energy Mix` | Fossil vs renewables labels for the donut |
| `All Measures` | KPI and trend measures |

## 📁 Repository Structure

```text
green_metric0s/
├── Green_Metrics.pbix              # Power BI report
├── green_metrics.py                # Python analysis (pandas + matplotlib)
├── green_metrics.sql               # SQL queries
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

## 🚀 Getting Started

**Power BI:** open `Green_Metrics.pbix` in Power BI Desktop.

**Python**
```bash
pip install pandas matplotlib
python green_metrics.py
```
**SQL:**
 open `green_metrics.sql` in your SQL tool and run the queries. The data file is in `green-metrics-egypt/source/data/owid-energy-data.csv`.

## 🛣️ Roadmap

- [x] Data model and DAX measures
- [x] Power BI dashboard with sidebar navigation
- [x] Python and SQL versions
- [ ] Governorate-level electricity consumption
- [ ] Dynamic insight text driven by the selected year

## 📚 Data Source

[Our World in Data: Energy dataset](https://github.com/owid/energy-data), which includes Energy Institute Statistical Review data.

---

<div align="center">

**Built by Farida Mohammed**
</div>
