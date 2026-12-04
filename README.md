# HERPATH INDIA — Women's Education-to-Employment Gap Analytics

An end-to-end, lightweight Data Analytics mini-project analyzing the relationship between women's educational attainment and workforce participation across **640 districts** and **35 States/UTs** in India using **Census of India 2011** data.

## Project Structure
- `data/raw/` — Original Census 2011 dataset (`india_districts_census_2011.csv`)
- `data/processed/` — Cleaned district & state CSVs + SQLite database (`herpath_india.db`)
- `src/` — Python scripts for data collection, cleaning, and exploratory/gap analysis
- `sql/analysis_queries.sql` — Verified SQLite queries (JOINs, subqueries, CASE, aggregations)
- `notebooks/women_education_employment_analysis.ipynb` — Jupyter Notebook
- `dashboard/app.py` — Interactive Streamlit + Plotly dashboard
- `reports/` — Data cleaning report, methodology, findings, and generated charts

## How to Run
```bash
# 1. Clean data & build SQLite database
python src/data_cleaning.py

# 2. Run exploratory & gap analysis + generate charts
python src/analysis.py

# 3. Launch interactive dashboard
streamlit run dashboard/app.py
```
