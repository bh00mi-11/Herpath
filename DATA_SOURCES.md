# Data Sources Documentation — HERPATH INDIA

## 1. Primary Dataset: Census of India 2011 — District-Level Demographic, Education & Employment Dataset
- **Dataset Name:** `india_districts_census_2011.csv`
- **Original Publisher:** Office of the Registrar General & Census Commissioner, India (Ministry of Home Affairs, Government of India)
- **Mirror / Download URL:** `https://raw.githubusercontent.com/mrinalcs/india-literacy/master/india-districts-census-2011.csv`
- **Download Date:** 2026-12-03
- **Granularity:** 640 Districts across 35 States/Union Territories of India
- **Reporting Period:** Census 2011
- **Key Variables Used:**
  - Geography: `District code`, `State name`, `District name`
  - Population: `Population`, `Male`, `Female`
  - Literacy: `Literate`, `Male_Literate`, `Female_Literate`
  - Employment / Workforce: `Workers`, `Male_Workers`, `Female_Workers`, `Main_Workers`, `Marginal_Workers`, `Non_Workers`, `Cultivator_Workers`, `Agricultural_Workers`, `Household_Workers`, `Other_Workers`
  - Education Attainment: `Below_Primary_Education`, `Primary_Education`, `Middle_Education`, `Secondary_Education`, `Higher_Education`, `Graduate_Education`, `Illiterate_Education`, `Total_Education`
- **Licence:** Publicly available Government of India Census data (Open Data).
- **Limitations & Methodological Notes:**
  1. **Reference Year:** Census 2011 is the most recent complete district-level decennial census in India (the 2021 Census was delayed).
  2. **State Boundaries:** Reflects 2011 state/UT boundaries (e.g., Andhra Pradesh includes Telangana; Jammu & Kashmir is undivided).
  3. **Gender Disaggregation of Education Levels:** `Female_Literate` and `Female_Workers` are directly gender-disaggregated, whereas `Graduate_Education` and `Higher_Education` are total district counts (not split by gender in this table).
  4. **Workforce Definition:** Census defines "Workers" as anyone who participated in any economically productive activity for any length of time during the reference period (Main Workers: ≥6 months; Marginal Workers: <6 months). `Non_Workers` includes students, homemakers, retirees, and job seekers—so `Non_Workers` is **not** equivalent to "unemployed".

## 2. Recent Official National Datasets (PLFS & AISHE)
- **Periodic Labour Force Survey (PLFS) 2022–23 & 2023–24 (`data/external/plfs_national_trends.csv`):**
  - **Publisher:** Ministry of Statistics and Programme Implementation (MoSPI), Government of India (via Press Information Bureau `pib.gov.in`).
  - **Coverage:** All-India, Rural, and Urban Female LFPR & WPR (Age 15+, Usual Status `ps+ss`).
  - **Limitation:** National-level aggregates only; state-wise and education-qualification microdata tables are not included in this lightweight CSV.
- **All India Survey on Higher Education (AISHE) 2021–22 (`data/external/aishe_national_summary.csv`):**
  - **Publisher:** Department of Higher Education, Ministry of Education, Government of India (`aishe.gov.in`, `dohe-education.gov.in`).
  - **Coverage:** All-India Higher Education Enrolment (4.33 crore total, 2.07 crore female), Female GER (28.5), Male GER (28.3), and Gender Parity Index (1.01).

## 3. Attempted & Excluded Sources
- **World Bank Open Data API (`api.worldbank.org`):** Attempted programmatic download of multi-year national time-series indicators (LFPR, WPR, Unemployment, Tertiary Enrolment) via `src/data_collection.py`, but the API endpoint timed out on the local network. Documented as a limitation; the project therefore focuses on **deep, verifiable 640-district / 35-state cross-sectional analysis** using the official Census 2011 dataset.
