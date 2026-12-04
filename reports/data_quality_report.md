# Data Quality Report — HERPATH INDIA

## 1. Dataset Summary Table

| Dataset | File Path | Rows | Columns | Missing Values | Duplicate Rows | Key Data Types |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Census 2011 (Raw)** | `data/raw/india_districts_census_2011.csv` | 640 | 118 | 0 (in 27 selected cols) | 0 | `int64`, `object` |
| **Districts Cleaned** | `data/processed/districts_cleaned.csv` | 640 | 37 | 0 | 0 | `int64`, `float64`, `object` |
| **States Summary** | `data/processed/states_summary.csv` | 35 | 37 | 0 | 0 | `int64`, `float64`, `object` |
| **PLFS National Trends** | `data/external/plfs_national_trends.csv` | 6 | 5 | 0 | 0 | `object`, `float64` |
| **AISHE National Summary** | `data/external/aishe_national_summary.csv` | 1 | 8 | 0 | 0 | `object`, `float64` |

## 2. Cleaning Operations Performed (`src/data_cleaning.py`)
1. **Column Standardization:** Selected 27 relevant demographic, literacy, education, and workforce columns from Census 2011 and renamed to `snake_case`.
2. **State Name Standardization:** Trimmed whitespace, applied Title Case, and unified `&` vs `and` (e.g., `Andaman & Nicobar Islands` → `Andaman and Nicobar Islands`, `Nct Of Delhi` → `NCT of Delhi`).
3. **Derived Indicators:** Computed `female_literacy_rate`, `female_wpr`, `male_wpr`, `wpr_gender_gap`, `graduate_rate`, and `edu_emp_gap_index` (`Z(Female Literacy) - Z(Female WPR)`).
4. **Aggregation Integrity:** State-level rates were calculated from summed raw counts—never by averaging district percentages.
5. **SQLite Storage:** Exported `districts` and `states` tables to `data/processed/herpath_india.db`.
