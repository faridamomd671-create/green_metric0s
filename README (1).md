# Green Metrics · Egypt

Power BI dashboard, Python script and SQL queries analysing Egypt's energy mix, renewables share and carbon intensity, built on the [Our World in Data](https://github.com/owid/energy-data) energy dataset for a Digital Egypt initiative project.

![Dashboard preview](dashboard/preview_python.png)

## Key findings (Egypt, 2024)

| Metric | Value |
|---|---|
| Total primary energy | 1,126 TWh |
| Renewables share of electricity | 11.6% |
| Fossil share of electricity | 88.4% |
| Carbon intensity | 572 gCO₂/kWh |
| Progress to the 2030 target (42% renewables) | ~28% |

## Repository structure

```
.
├── Green_Metrics.pbix            # Power BI report (4 pages: Overview, Egypt Overview, Energy Mix, Emissions)
├── analysis/
│   ├── green_metrics.py          # Python version (pandas + matplotlib)
│   ├── green_metrics_sqlserver.sql          # T-SQL: create DB, load CSV, run queries
│   ├── green_metrics_sqlite_postgres.sql    # same queries for SQLite / PostgreSQL
│   └── data/                     # fact_energy.csv, targets.csv
├── dashboard/                    # screenshots / previews
└── green-metrics-egypt/          # documentation, infographic, presentation, source (DAX, Power Query, raw OWID data)
```

## Run the Python version

```bash
pip install pandas matplotlib
cd analysis
python green_metrics.py --country Egypt --year 2024
```

Produces `green_metrics_dashboard.png` with KPI cards, renewables-by-year bars, energy mix donut, country-by-year heatmap and Egypt vs peers.

## Run the SQL version (SQL Server)

1. Copy `analysis/data/` to `C:\Temp\green_metrics\data`.
2. Open `analysis/green_metrics_sqlserver.sql` in SSMS.
3. Run the **SETUP** section once, then the **QUERIES** section.

## Data

Source: Our World in Data energy dataset (includes Energy Institute Statistical Review data). Peers compared: Morocco, Saudi Arabia, Algeria, South Africa and World.

## Tools

Power BI (DAX, Power Query), Python (pandas, matplotlib), SQL Server / T-SQL.
