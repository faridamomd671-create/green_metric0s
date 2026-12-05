-- Green Metrics: SQL version of the Power BI measures (SQLite / PostgreSQL compatible)
-- Tables: fact_energy (data/fact_energy.csv), targets (data/targets.csv)
-- Replace :country and :year with your values (e.g. 'Egypt', 2024).

-- 1) KPI cards ------------------------------------------------------------
SELECT
  SUM(primary_energy_consumption)  AS total_primary_energy_twh,   -- Total Primary Energy (TWh)
  AVG(renewables_share_elec)       AS renewables_share_pct,       -- Renewables Share (%)
  AVG(fossil_share_elec)           AS fossil_share_pct,           -- Fossil Share (%)
  AVG(carbon_intensity_elec)       AS carbon_intensity_gco2_kwh,  -- Carbon Intensity
  AVG(energy_per_capita)           AS energy_per_capita           -- Energy per Capita
FROM fact_energy
WHERE country = :country AND year = :year;

-- 2) YoY changes (Energy Growth %, Renewables Change %, Carbon Change %) --
WITH y AS (
  SELECT year,
         SUM(primary_energy_consumption) AS energy,
         AVG(renewables_share_elec)      AS ren,
         AVG(fossil_share_elec)          AS fossil,
         AVG(carbon_intensity_elec)      AS carbon
  FROM fact_energy WHERE country = :country GROUP BY year
)
SELECT year,
       (energy - LAG(energy) OVER (ORDER BY year)) * 1.0 / LAG(energy) OVER (ORDER BY year) AS energy_growth_pct,
       (ren    - LAG(ren)    OVER (ORDER BY year)) * 1.0 / LAG(ren)    OVER (ORDER BY year) AS renewables_change_pct,
       ren - LAG(ren) OVER (ORDER BY year)                                                  AS renewables_yoy_pt,
       (carbon - LAG(carbon) OVER (ORDER BY year)) * 1.0 / LAG(carbon) OVER (ORDER BY year) AS carbon_change_pct
FROM y ORDER BY year;

-- 3) Renewables share by year + 2030 target progress ----------------------
SELECT f.year,
       AVG(f.renewables_share_elec)                        AS renewables_share_pct,
       t.renewables_target_pct                             AS target_pct,
       AVG(f.renewables_share_elec) / t.renewables_target_pct AS target_progress
FROM fact_energy f CROSS JOIN targets t
WHERE f.country = :country AND f.year BETWEEN 2015 AND 2024
GROUP BY f.year, t.renewables_target_pct
ORDER BY f.year;

-- 4) Energy mix (donut): fossil vs renewables for the selected year -------
SELECT 'Fossil fuels' AS source, AVG(fossil_share_elec)     AS share_pct FROM fact_energy WHERE country=:country AND year=:year
UNION ALL
SELECT 'Renewables',             AVG(renewables_share_elec)          FROM fact_energy WHERE country=:country AND year=:year;

-- 5) Egypt vs peers (bar chart) --------------------------------------------
SELECT country, AVG(renewables_share_elec) AS renewables_share_pct
FROM fact_energy
WHERE year = :year
  AND country IN ('Egypt','Morocco','Saudi Arabia','Algeria','South Africa','World')
GROUP BY country
ORDER BY renewables_share_pct DESC;

-- 6) Heatmap: country x year (renewables share) ---------------------------
SELECT country, year, ROUND(AVG(renewables_share_elec), 1) AS renewables_share_pct
FROM fact_energy
WHERE year BETWEEN 2015 AND 2024
  AND country IN ('Egypt','Morocco','Saudi Arabia','Algeria','South Africa','World')
GROUP BY country, year
ORDER BY country, year;

-- 7) Renewable electricity by source (area chart) --------------------------
SELECT year, SUM(solar_electricity) AS solar, SUM(wind_electricity) AS wind, SUM(hydro_electricity) AS hydro
FROM fact_energy WHERE country = :country GROUP BY year ORDER BY year;

-- 8) Country rank by renewables share (Renewables Country Rank) -----------
SELECT country, AVG(renewables_share_elec) AS renewables_share_pct,
       DENSE_RANK() OVER (ORDER BY AVG(renewables_share_elec) DESC) AS rnk
FROM fact_energy WHERE year = :year AND entity_type = 'Country/Territory'
GROUP BY country;
