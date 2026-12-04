# Data Cleaning Report — HERPATH INDIA

## 1. Raw Dataset Summary
- **File:** `data/raw/india_districts_census_2011.csv`
- **Raw Dimensions:** 640 rows (districts), 118 columns
- **Duplicate Rows:** 0
- **Duplicate District Codes:** 0
- **Missing Values (in 27 selected columns):** 0

## 2. Transformations Applied (`src/data_cleaning.py`)
1. **Column Selection & Renaming:** Selected 27 relevant demographic, literacy, education-level, and workforce columns and standardized to `snake_case`.
2. **State Name Standardization:** Trimmed whitespace, applied Title Case, and unified `&` vs `and` (e.g., `Andaman & Nicobar Islands` → `Andaman and Nicobar Islands`, `Nct Of Delhi` → `NCT of Delhi`).
3. **Rate Calculations (District & State Level):**
   - `female_literacy_rate` = `(female_literate / female_pop) * 100`
   - `female_wpr` = `(female_workers / female_pop) * 100`
   - `male_wpr` = `(male_workers / male_pop) * 100`
   - `wpr_gender_gap` = `male_wpr - female_wpr`
   - `graduate_rate` = `(edu_graduate / edu_total) * 100`
4. **State Aggregation:** Aggregated all raw counts by `state_name` (35 States/UTs) *before* computing rates—never averaging district percentages.
5. **Database Export:** Loaded both `districts` and `states` tables into `data/processed/herpath_india.db`.
