"""
HERPATH INDIA - Data Cleaning & Preprocessing Script
Cleans Census 2011 district-level data, standardizes state names,
computes gender-disaggregated education & employment rates,
aggregates state-level metrics from raw counts, and loads into SQLite.
"""
import os
import sqlite3
import pandas as pd
import numpy as np

RAW_PATH = os.path.join("data", "raw", "india_districts_census_2011.csv")
PROC_DIR = os.path.join("data", "processed")
os.makedirs(PROC_DIR, exist_ok=True)


def clean_data():
    df_raw = pd.read_csv(RAW_PATH)
    print(f"Raw shape: {df_raw.shape}")
    print(f"Duplicate rows in raw: {df_raw.duplicated().sum()}")
    print(f"Duplicate District codes: {df_raw['District code'].duplicated().sum()}")

    cols_map = {
        "District code": "district_code",
        "State name": "state_name",
        "District name": "district_name",
        "Population": "population",
        "Male": "male_pop",
        "Female": "female_pop",
        "Literate": "literate_total",
        "Male_Literate": "male_literate",
        "Female_Literate": "female_literate",
        "Workers": "workers_total",
        "Male_Workers": "male_workers",
        "Female_Workers": "female_workers",
        "Main_Workers": "main_workers",
        "Marginal_Workers": "marginal_workers",
        "Non_Workers": "non_workers",
        "Cultivator_Workers": "cultivator_workers",
        "Agricultural_Workers": "agricultural_workers",
        "Household_Workers": "household_workers",
        "Other_Workers": "other_workers",
        "Below_Primary_Education": "edu_below_primary",
        "Primary_Education": "edu_primary",
        "Middle_Education": "edu_middle",
        "Secondary_Education": "edu_secondary",
        "Higher_Education": "edu_higher",
        "Graduate_Education": "edu_graduate",
        "Illiterate_Education": "edu_illiterate",
        "Total_Education": "edu_total",
    }

    df = df_raw[list(cols_map.keys())].rename(columns=cols_map).copy()

    # Standardize state and district names
    df["state_name"] = df["state_name"].astype(str).str.strip().str.title()
    df["state_name"] = df["state_name"].replace({
        "Andaman & Nicobar Islands": "Andaman and Nicobar Islands",
        "Nct Of Delhi": "NCT of Delhi",
        "Jammu & Kashmir": "Jammu and Kashmir",
        "Dadra & Nagar Haveli": "Dadra and Nagar Haveli",
        "Daman & Diu": "Daman and Diu",
    })
    df["district_name"] = df["district_name"].astype(str).str.strip()

    # Check missing values
    missing = df.isnull().sum()
    print(f"Total missing values in selected columns: {missing.sum()}")

    # Compute district-level rates
    df["female_literacy_rate"] = (df["female_literate"] / df["female_pop"] * 100).round(2)
    df["male_literacy_rate"] = (df["male_literate"] / df["male_pop"] * 100).round(2)
    df["literacy_gender_gap"] = (df["male_literacy_rate"] - df["female_literacy_rate"]).round(2)

    df["female_wpr"] = (df["female_workers"] / df["female_pop"] * 100).round(2)
    df["male_wpr"] = (df["male_workers"] / df["male_pop"] * 100).round(2)
    df["wpr_gender_gap"] = (df["male_wpr"] - df["female_wpr"]).round(2)

    df["graduate_rate"] = (df["edu_graduate"] / df["edu_total"] * 100).round(2)
    df["higher_edu_rate"] = ((df["edu_higher"] + df["edu_graduate"]) / df["edu_total"] * 100).round(2)
    df["marginal_worker_share"] = (df["marginal_workers"] / df["workers_total"] * 100).round(2)
    df["agri_worker_share"] = ((df["cultivator_workers"] + df["agricultural_workers"]) / df["workers_total"] * 100).round(2)

    districts_out = os.path.join(PROC_DIR, "districts_cleaned.csv")
    df.to_csv(districts_out, index=False)
    print(f"Saved {districts_out} ({len(df)} districts, {df['state_name'].nunique()} states/UTs)")

    # Aggregate to state level from raw counts (never averaging percentages)
    num_cols = [c for c in df.columns if c not in ["district_code", "state_name", "district_name"] and not c.endswith("_rate") and not c.endswith("_gap") and not c.endswith("_share") and not c.endswith("_wpr")]
    state_df = df.groupby("state_name", as_index=False)[num_cols].sum()
    state_df["district_count"] = df.groupby("state_name")["district_code"].count().values

    state_df["female_literacy_rate"] = (state_df["female_literate"] / state_df["female_pop"] * 100).round(2)
    state_df["male_literacy_rate"] = (state_df["male_literate"] / state_df["male_pop"] * 100).round(2)
    state_df["literacy_gender_gap"] = (state_df["male_literacy_rate"] - state_df["female_literacy_rate"]).round(2)

    state_df["female_wpr"] = (state_df["female_workers"] / state_df["female_pop"] * 100).round(2)
    state_df["male_wpr"] = (state_df["male_workers"] / state_df["male_pop"] * 100).round(2)
    state_df["wpr_gender_gap"] = (state_df["male_wpr"] - state_df["female_wpr"]).round(2)

    state_df["graduate_rate"] = (state_df["edu_graduate"] / state_df["edu_total"] * 100).round(2)
    state_df["higher_edu_rate"] = ((state_df["edu_higher"] + state_df["edu_graduate"]) / state_df["edu_total"] * 100).round(2)
    state_df["marginal_worker_share"] = (state_df["marginal_workers"] / state_df["workers_total"] * 100).round(2)
    state_df["agri_worker_share"] = ((state_df["cultivator_workers"] + state_df["agricultural_workers"]) / state_df["workers_total"] * 100).round(2)

    # Project-developed Education-to-Employment Gap Indicator (Z-score standardized)
    # Positive gap = higher-than-average female literacy relative to female WPR
    lit_z = (state_df["female_literacy_rate"] - state_df["female_literacy_rate"].mean()) / state_df["female_literacy_rate"].std()
    wpr_z = (state_df["female_wpr"] - state_df["female_wpr"].mean()) / state_df["female_wpr"].std()
    state_df["edu_emp_gap_index"] = (lit_z - wpr_z).round(3)

    states_out = os.path.join(PROC_DIR, "states_summary.csv")
    state_df.to_csv(states_out, index=False)
    print(f"Saved {states_out} ({len(state_df)} states/UTs)")

    # Save to SQLite
    db_path = os.path.join(PROC_DIR, "herpath_india.db")
    conn = sqlite3.connect(db_path)
    df.to_sql("districts", conn, if_exists="replace", index=False)
    state_df.to_sql("states", conn, if_exists="replace", index=False)
    conn.close()
    print(f"Saved SQLite database: {db_path}")


if __name__ == "__main__":
    clean_data()
