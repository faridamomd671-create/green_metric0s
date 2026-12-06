# Green Metrics - Documentation fixes (ready to paste)

Each item says where it goes in the documentation, what is wrong now, and the replacement text.
Items marked **[decision]** need your answer first. Items marked **[after final .pbix]** depend on the dashboard that your teammates are still finishing.

---

## 0. Check first: OWID_ codes and Entity_Type  (affects sections 1.4, 3.3, 5.5, test TC-03)

**Problem.** The documentation says some OWID aggregates carry `OWID_` codes and that Entity_Type must test the code prefix. The Power Query in `Power_Query.txt` only tests for a blank `iso_code`. In many OWID files "World" carries `OWID_WRL`, which would be labelled Country/Territory and would show up in country slicers and be added to country totals. (`OWID_KOS` is Kosovo, a real country.)

**Check (2 minutes).** Power BI, Table view, `Dim_Entity`, filter `iso_code` for values that start with `OWID`. Look at which rows appear and what their Entity_Type is.

**If World (or other aggregates) appear as Country/Territory,** change this step in the `Fact_Energy` query (Advanced editor) and in `Power_Query.txt`:

```
#"Inserted conditional column" = Table.AddColumn(#"Choose columns", "Entity_Type", each if [iso_code] = null or Text.Trim([iso_code]) = "" or ([iso_code] <> "OWID_KOS" and Text.StartsWith([iso_code], "OWID_")) then "Aggregate" else "Country/Territory"),
```

Then section 5.5 step 4 becomes:

> 4. Add Entity_Type. A row is "Aggregate" when `iso_code` is blank or is an `OWID_` code other than `OWID_KOS` (Kosovo, a country). All other rows are "Country/Territory".

**If only `OWID_KOS` appears,** the code is fine. Then section 5.5 step 4 and risk R1 should say:

> Entity_Type is "Aggregate" when `iso_code` is blank (World, continents and income groups), otherwise "Country/Territory".

Either way, the country slicer on the report needs a visual-level filter `Dim_Entity[Entity_Type] = Country/Territory`, otherwise test TC-03 ("slicer lists countries only") will fail.

---

## 1. Section 1.3 - Task Assignment and Roles

Delete the sentence "All four team members have a row above." (it is a drafting note).
Check the spelling of all four names against the official DEPI registration. "Haassan" looks like a typo.

---

## 2. Section 3.2 - Use case summary

The summary lists UC3, UC4, UC5, UC6 and UC8, but the diagram has UC1 to UC8. Add these rows:

| Use case | Actor | Main flow |
|---|---|---|
| UC1 Load and clean energy data | Student / Analyst | Import the OWID CSV, set data types, filter 2000-2024, keep the needed columns, add Entity_Type |
| UC2 Maintain star schema and DAX measures | Student / Analyst | Build Fact_Energy and the dimension tables, set relationships, write and test measures |
| UC7 Read key insights and source line | Report viewer | Read the insights panel and the source line on the Overview page |

---

## 3. Data sources (FR1, TC-01, Figure 3, section 4.5, section 5.5 step 1, section 7.2, footer of the wireframe)

**Problem.** The documentation lists two sources (OWID and the Energy Institute Statistical Review) and says "both sources load". The project loads one file, `owid-energy-data.csv`. That OWID file already contains Energy Institute data.

Replace with:

- **FR1:** Import the OWID energy dataset (`owid-energy-data.csv`), which includes data from the Energy Institute Statistical Review.
- **TC-01:** The OWID CSV loads without error. Expected: refresh completes, no error rows.
- **Section 4.5, Data sources:** OWID energy dataset (CSV), built on the Energy Institute Statistical Review and other sources.
- **Section 5.5 step 1:** Download the OWID energy dataset (`owid-energy-data.csv`).
- Figure 3 (architecture): show one source box, "OWID energy dataset (CSV, includes Energy Institute data)".

**Download date.** The text says "downloaded December 2026" in several places. Confirm the real download date (ask the teammate who downloaded the file, or check the file properties) and use that date everywhere. The file reached you through WhatsApp in late November, so December may be wrong. **[decision]**

---

## 4. Section 4.2 - Data model

**Energy Mix.** The ERD and the text describe a long table (country, year, source, value) related to Dim_Entity. The real table is a two-row helper table with no relationship.

Replace the sentence "Energy Mix relates to Dim_Entity on country." with:

> Energy Mix is a two-row helper table (Source: "Fossil fuels", "Renewables") with no relationship. The measure Mix Value reads it to feed the energy-mix donut.

Replace the Energy Mix row of the schema table with:

| Table | Column | Type | Key | Notes |
|---|---|---|---|---|
| Energy Mix | Source | Text | | "Fossil fuels", "Renewables"; disconnected helper table |

Redraw Figure 4: remove the 1:* line between Dim_Entity and Energy Mix and show Energy Mix with the single column Source and no connection.

**Other schema rows.**

- Dim_Entity, Entity_Type, Notes: "Country/Territory or Aggregate".
- Targets, Renewables_Target_Pct: type "Whole number", notes "42 (source in risk R5)".
- Fact_Energy, gdp: type "Whole number" (the Power Query sets Int64).

---

## 5. Sections 5.1, 5.2, 5.3, 5.4 - Repository, README, configuration, naming

**Problem.** The documentation describes a repository that is different from the one you are uploading (`powerbi/GreenMetrics.pbix`, `data/raw`, `docs`, feature branches, pull requests, "Power Query parameters").

**5.1 Repository and Branching** - replace with:

> The deliverables are uploaded to the GitHub repository `green-metrics-egypt`.
>
> ```
> green-metrics-egypt/
>   README.md
>   source/
>     Green_Metrics.pbix
>     DAX_Measures.txt
>     Power_Query.txt
>     data/owid-energy-data.csv
>   presentation/
>   infographic/
>   documentation/
> ```
>
> Branching: the repository uses a single main branch. Files were added by upload with short commit messages (for example "Add project deliverables").
> Binary .pbix files do not merge. Only one person edits the .pbix at a time; others work on documentation or data.
> CI/CD: not used. A .pbix has no build step.

**[decision]** The same section says the team leader uploads to the Skills Dynamix company GitHub, "not to a personal account" (also risk R8 and the deployment notes). If you are uploading to your own account, either the leader uploads the same files to the company repository, or this sentence and R8 must change. Confirm with the team leader before submission.

**5.2 README Content** - replace the paths:

- "Download Green_Metrics.pbix from the source folder."
- "If the file does not open, rebuild it from `source/data/owid-energy-data.csv` and the steps in section 5.5 and `source/Power_Query.txt`."
- Refresh: "Keep the CSV in `source/data` with the same file name and column names. In Power BI Desktop: Home, Transform data, Data source settings, Change Source, choose the CSV. Click Home, Refresh."

**5.3 Configuration and Execution** - replace the first bullet with:

> Configuration: the CSV path is set in the Source step of the Fact_Energy query. Change it with Home, Transform data, Data source settings, Change Source.

**5.4 Naming Conventions:**

- Files row, example: `Green_Metrics.pbix`.
- Measures row: "Readable name with unit in brackets, stored in the tables where they are used (Fact_Energy, Targets)". Also change the non-functional requirement "measures in a dedicated measure table" to "measures grouped in Fact_Energy and Targets".
- Remove the Branches row, or keep it only if branches are used.

---

## 6. Section 5.5 - Data preparation steps

Replace steps 1 to 9 with:

1. Download the OWID energy dataset CSV (`owid-energy-data.csv`).
2. Load it into Power Query. Promote the first row to headers and set data types (year as whole number, indicators as decimal).
3. **Filter year to 2000-2024.**
4. Keep the 24 columns used in the project: country, year, iso_code, population, gdp, carbon_intensity_elec, electricity_demand, electricity_generation, energy_per_capita, fossil_share_elec, fossil_share_energy, greenhouse_gas_emissions, hydro_electricity, hydro_share_elec, low_carbon_share_elec, per_capita_electricity, primary_energy_consumption, renewables_electricity, renewables_share_elec, renewables_share_energy, solar_electricity, solar_share_elec, wind_electricity, wind_share_elec.
5. Add Entity_Type (see item 0 for the final rule).
6. Leave missing values as null. Do not fill with 0.
7. Build Dim_Entity from the distinct country, iso_code and Entity_Type of Fact_Energy. Create Dim_Year for 2000-2024.
8. Create the Targets table: Target_Year 2030, Renewables_Target_Pct 42. Create the Energy Mix helper table (Source: Fossil fuels, Renewables).
9. Load, then create the relationships in section 4.2 (one-to-many, single direction).

---

## 7. Section 5.6 and 7.2 - DAX measures

**Problem.** Section 5.6 lists seven "reference" measures that do not match the file: names differ (`Total Primary Energy`, `YoY Energy Growth (%)`), `Total Primary Energy PY` does not exist, and Gap to Target has the opposite sign (target minus share). The file has 13 measures. Section 7.2 says "Seven reference DAX measures"; change it to "Thirteen DAX measures".

Replace section 5.6 with the contents of `source/DAX_Measures.txt` (the measures below), and keep the note about aggregates:

```
Total Primary Energy (TWh) = SUM ( Fact_Energy[primary_energy_consumption] )
Renewables Share (%)       = AVERAGE ( Fact_Energy[renewables_share_elec] )
Fossil Share (%)           = AVERAGE ( Fact_Energy[fossil_share_elec] )
Carbon Intensity (gCO2/kWh)= AVERAGE ( Fact_Energy[carbon_intensity_elec] )
Energy per Capita          = AVERAGE ( Fact_Energy[energy_per_capita] )
Total Energy (Display)     = FORMAT ( [Total Primary Energy (TWh)], "#,##0" )

YoY Energy Growth % =
VAR CurrYear = MAX ( Dim_Year[Year] )
VAR Curr     = [Total Primary Energy (TWh)]
VAR Prev =
    CALCULATE ( [Total Primary Energy (TWh)], ALL ( Dim_Year[Year] ), Dim_Year[Year] = CurrYear - 1 )
RETURN
    IF ( HASONEVALUE ( Dim_Year[Year] ), DIVIDE ( Curr - Prev, Prev ) )

Renewables Share YoY (pt) =
VAR CurrYear = MAX ( Dim_Year[Year] )
VAR Prev =
    CALCULATE ( [Renewables Share (%)], ALL ( Dim_Year[Year] ), Dim_Year[Year] = CurrYear - 1 )
RETURN
    IF ( HASONEVALUE ( Dim_Year[Year] ), [Renewables Share (%)] - Prev )

Carbon Intensity YoY % =
VAR CurrYear = MAX ( Dim_Year[Year] )
VAR Prev =
    CALCULATE ( [Carbon Intensity (gCO2/kWh)], ALL ( Dim_Year[Year] ), Dim_Year[Year] = CurrYear - 1 )
RETURN
    IF ( HASONEVALUE ( Dim_Year[Year] ), DIVIDE ( [Carbon Intensity (gCO2/kWh)] - Prev, Prev ) )

Renewables Target (%) = MAX ( Targets[Renewables_Target_Pct] )
Gap to Target (pp)    = [Renewables Share (%)] - [Renewables Target (%)]
Target Progress %     = DIVIDE ( [Renewables Share (%)], [Renewables Target (%)] )

Mix Value =
SWITCH ( SELECTEDVALUE ( 'Energy Mix'[Source] ),
    "Fossil fuels", [Fossil Share (%)],
    "Renewables",   [Renewables Share (%)] )
```

Note to keep: Dim_Year[Year] is a whole number, not a date, so the year-over-year measures step back one year with `CurrYear - 1` instead of using `SAMEPERIODLASTYEAR`. Gap to Target is negative when the share is below the target.

Related edits:

- Section 2.2: change "Add a 'Gap to Target' measure and card: the 2030 target minus the latest renewables share" to "Add a Gap to Target card (the measure Gap to Target (pp) already exists; it is negative when the share is below the target)".
- Bug log B4: status "Fixed: measure added; card still to add".
- Bug log B3: resolution "Use the filter-based previous-year logic (section 5.6)".

---

## 8. Section 7.1 - User manual

The steps are numbered 10 to 17. Renumber them 1 to 8. Change the file name to `Green_Metrics.pbix` and "from the powerbi folder" to "from the source folder".

---

## 9. Section 7.3 - Presentation outline

The outline has 12 slides. Your presentation has 14. Update the table to match the final deck, slide by slide.

---

## 10. Risk R5 and Appendix A - the 42% target  (closes an open item)

The 42% figure is supported by several sources:

- IEA, "Egypt's Economic Strategy 2024-2030": renewable penetration of 42% by 2030 (https://www.iea.org/policies/18998-egypts-economic-strategy-for-2024-2030).
- Climate Action Tracker, Egypt country page (2025): reaffirmed 42% of the electricity mix by 2030 (https://climateactiontracker.org/countries/egypt/).
- Prime Minister Mostafa Madbouly at COP29 reaffirmed the 42% generation target (reported by Zawya: https://zawya.com/en/business/energy/egypt-reaffirms-42-renewable-energy-goal-for-2030-but-urges-international-help-npevek3h).

Replace the R5 mitigation and the Targets note with:

> Verified against the IEA policy database entry for Egypt's Economic Strategy 2024-2030 and Climate Action Tracker; reaffirmed at COP29. The target concerns the share of electricity generation. The value is stored in the Targets table so it changes in one place. If the assessors require a government document, add the Ministry of Electricity and Renewable Energy publication or Egypt's NDC.

Then remove "Official source for the 42% target" from Appendix A, or mark it "Closed".

---

## 11. Sections 4.4 and 3.3 - items that depend on the final dashboard  [after final .pbix]

Check each line against the final `.pbix`, and change the text (or the dashboard) so they agree:

- Colors (section 4.4): the text says "dark navy background"; the theme in the report is a dark green background with lime-green accents. Change the text, and redraw Figure 7 if the layout is different.
- Overview page content (section 1.1 and FR10 to FR12): line chart of renewables share against the 42% target, bar chart of Egypt against other countries, key-insights panel and source line. The page at the time of writing had KPI cards, slicers and a renewables share bar chart by year.
- FR3 / TC-03: the country slicer must show countries only (visual-level filter on Entity_Type, see item 0).
- Source line and "About" credits on the page (section 2.1, sources review).
- Slide count and the Gap to Target card (items 7 and 9).

---

## 12. Section 6 - testing (do this on the final .pbix)

Run TC-01 to TC-15 and fill in the "Actual" and "Result" columns, then fill the validation table in 6.4. A submission with blank test results looks unfinished, and the KPI "100% of test cases pass" cannot be claimed until they are filled.

Quick way to validate (6.4): open `owid-energy-data.csv` in Excel, filter `country = Egypt`, and compare the report values for the same year with these columns:

| Report measure | CSV column |
|---|---|
| Renewables Share (%) | renewables_share_elec |
| Carbon Intensity (gCO2/kWh) | carbon_intensity_elec |
| Total Primary Energy (TWh) | primary_energy_consumption |

Do the same for at least three years and three other countries.

---

# Part 2 - Updates after reviewing the GitHub repository

## 13. Python and SQL  (README, documentation 1.1 / 4.5 / 5.x, infographic Tech Stack, presentation)

The README says the project is delivered as a Power BI report, a Python script and a SQL file. The documentation lists only Power BI, Power Query, DAX, CSV, Git and GitHub, and the infographic Tech Stack shows the same list. The DEPI infographic template says to display only technologies that appear in the project document, so the three must agree. Pick one:

**Option A (keep Python and SQL, recommended because the files are already in the repository).** Add this to the documentation:

- Section 1.1, Technologies: "Power BI (.pbix), Power Query (M), DAX, CSV source files, Python (pandas, matplotlib) and SQL (T-SQL) scripts that reproduce the analysis, Git and GitHub for delivery."
- Section 5.1, repository tree: add `green_metrics.py` and `green_metrics.sql`.
- Section 6 (testing): add one test case, "TC-16: The Python script and the SQL query return the same Egypt 2024 values as the report" (renewables share, carbon intensity, primary energy).
- Infographic Tech Stack badges: add **Python** and **SQL Server**. Presentation: add the same two to the tools slide.

**Option B (remove them).** Delete the Python and SQL badges, the "delivered three ways" sentence, the two files from the tree and the Getting Started parts from the README.

Before choosing A, run both files once and compare their Egypt 2024 numbers with the report (1,126 TWh, 11.6%, 571.9 gCO2/kWh).

## 14. The 42% target - updated wording and sources (replaces the sources in item 10)

Egypt's second updated NDC, submitted in June 2023, moved the 42% renewables target from 2035 to 2030. Sources:

- Climate Action Tracker, Egypt targets page: 42% of renewable energy in the electricity generation mix by 2030 (https://climateactiontracker.org/countries/egypt/targets).
- Ministry of International Cooperation news item on the updated NDC, 27 June 2023 (https://moic.gov.eg/en/news/1095). It describes the 42% as installed capacity.
- IEA, "Egypt's Economic Strategy 2024-2030" (https://www.iea.org/policies/18998-egypts-economic-strategy-for-2024-2030).
- Reaffirmed at COP29 (Zawya report in item 10).

Wording matters: some official statements say **installed capacity**, others say **generation mix**. The dashboard measures the share of **electricity generation** (`renewables_share_elec`). Use this sentence in the documentation (risk R5, the Targets row in 4.2, section 4.1), the presentation and the infographic:

> Target: 42% of Egypt's electricity generation from renewable sources by 2030 (second updated NDC, June 2023). Some official statements express the target as installed capacity; this project compares the generation share.

## 15. Infographic - edits to check in the .pptx

1. Tech Stack: add Python and SQL Server if you chose option A in item 13.
2. Timeline: confirm that the overlapping date ranges (24-30 Nov, 28 Nov-2 Dec, 1-3 Dec, 1-4 Dec) are the same as the plan in documentation section 1.2.
3. Future Improvements: remove "Gap to Target card" if the card is added to the dashboard.
4. Core Features: keep only visuals that exist in the final .pbix (line chart against the 42% target, bar chart, insights panel).
5. Wording: change "Renewables share vs 2030 target" to "Renewables share of electricity vs 2030 target (42%)".
6. Header: the template shows "DEPI", "Digital Egypt Pioneers Initiative" and "Track:" as separate lines.
7. Export both .pptx and .pdf again after the edits and keep the names `Green_Metrics_Infographic.pptx` and `.pdf`.

## 16. Presentation - checklist (14 slides)

1. Match the outline in documentation 7.3 to the real 14 slides.
2. Add a "Recommendations" slide after "Key insights" (the five recommendations are in the README).
3. Use the same numbers everywhere: 11.6% (2024), 19.4% (2000), 1,126 TWh, 571.9 gCO2/kWh, gap 30.4 pp, progress about 28%.
4. Use the target sentence from item 14.

## 17. Repository - housekeeping

1. Rename the repository `green_metric0s` to `green-metrics-egypt` (Settings, Repository name). GitHub redirects the old link.
2. Confirm with the team leader where the final copy must live. The documentation says the leader uploads to the Skills Dynamix company GitHub. If the personal repository is the delivery, change that sentence in 5.1 and risk R8.
3. Keep one final `.pbix` in the repository. If `green-metrics-egypt/source/` also holds a copy, remove one so reviewers do not open an older file.
4. Replace the repository description ("No description") with: "Power BI dashboard on Egypt's 2030 renewables target (OWID data)", and add topics: power-bi, dax, power-query, energy, egypt, data-analysis.
