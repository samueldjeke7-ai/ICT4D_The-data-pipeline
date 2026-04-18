# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

This is an ICT4D (Information and Communication Technology for Development) data pipeline investigating whether primary schools in lower-income Paris arrondissements are exposed to higher NO2 pollution levels. The research question and hypotheses live in `01-define/hypothesis.md`.

## Running the Pipeline

All scripts must be run from the **repository root** — they use relative paths like `data/raw/` and `data/processed/`.

Run each stage in order:

```bash
python 05-clean/clean_schools.py       # produces data/processed/schools_tidy.csv
python 05-clean/fix_merge.py           # produces data/processed/schools_with_income.csv
python 06-analyze/perform_analysis.py  # produces data/processed/final_analysis_data.csv
```

No build step, no test suite, no linting configuration exists in this repo.

## Pipeline Architecture

The project follows a numbered-folder pipeline pattern (steps 03 and 04 are absent — data acquisition was done manually):

```
01-define/   → Research question & horizon table design
02-find/     → Data source inventory and retrieval strategy
05-clean/    → Python scripts that tidy and merge raw data
06-analyze/  → Python script that applies NO2 estimates and tests H1
data/raw/    → Immutable source files (never overwrite)
data/processed/ → All script outputs land here
```

**Data flow:**

`paris_schools.csv` (semicolon-delimited, French column names, multi-year)
→ `clean_schools.py` filters to 2022-2023, extracts lat/lon from `geo_point_2d`, renames columns to English
→ `schools_tidy.csv`

`schools_tidy.csv` + `paris_income.csv`
→ `fix_merge.py` joins on `schools.insee_code == income.arrondissement_code`
→ `schools_with_income.csv`

`schools_with_income.csv`
→ `perform_analysis.py` adds hardcoded per-arrondissement NO2 estimates (µg/m³), cuts income into quartiles, prints H1 results
→ `final_analysis_data.csv`

## Key Data Conventions

- **INSEE codes** are 5-digit integers (`75101`–`75120`) representing Paris arrondissements; they are the join key across all datasets.
- `paris_schools.csv` uses **semicolons** as the delimiter — always pass `sep=';'` when reading it.
- The raw schools file contains rows for multiple academic years; `clean_schools.py` filters to `'Année scolaire' == '2022-2023'`. Rows without that value in the `Année scolaire` column are dropped.
- NO2 values in `perform_analysis.py` are **estimated constants** (not fetched live) derived from Airparif background data. If real sensor data becomes available it should replace the `no2_data` dict.
- The `geo_point_2d` field in the raw schools CSV is a `"lat,lon"` string — split on comma, cast to float for coordinates.

## Data Sources

Documented in `02-find/sources.md`:
- Schools: Ville de Paris open data portal (CSV)
- Income (IRIS level): INSEE `median_income` by arrondissement
- Air quality: Airparif ArcGIS API (currently approximated with hardcoded values)
- Geo boundaries: IGN IRIS GeoJSON (not yet used in current scripts)
