"""
HERPATH INDIA - Exploratory & Education-to-Employment Gap Analysis
Generates summary statistics, correlation analysis, quadrant classification,
and publication-quality charts from cleaned Census 2011 data.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

STATES_PATH = os.path.join("data", "processed", "states_summary.csv")
DISTRICTS_PATH = os.path.join("data", "processed", "districts_cleaned.csv")
FIG_DIR = os.path.join("reports", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted")
SOURCE_NOTE = "Source: Census of India 2011 (Office of the Registrar General & Census Commissioner)"


def run_analysis():
    states = pd.read_csv(STATES_PATH)
    districts = pd.read_csv(DISTRICTS_PATH)

    # 1. National Aggregates (computed from raw counts)
    nat_fem_lit = states["female_literate"].sum() / states["female_pop"].sum() * 100
    nat_male_lit = states["male_literate"].sum() / states["male_pop"].sum() * 100
    nat_fem_wpr = states["female_workers"].sum() / states["female_pop"].sum() * 100
    nat_male_wpr = states["male_workers"].sum() / states["male_pop"].sum() * 100
    nat_grad = states["edu_graduate"].sum() / states["edu_total"].sum() * 100

    print("=== NATIONAL AGGREGATES (Census 2011) ===")
    print(f"Total Population: {states['population'].sum():,}")
    print(f"Female Literacy Rate (all-age pop): {nat_fem_lit:.2f}% | Male: {nat_male_lit:.2f}%")
    print(f"Female WPR: {nat_fem_wpr:.2f}% | Male WPR: {nat_male_wpr:.2f}% | Gender Gap: {nat_male_wpr - nat_fem_wpr:.2f} pp")
    print(f"Graduate Education Share: {nat_grad:.2f}%")

    # 2. Correlation Analysis
    corr_lit_wpr = states["female_literacy_rate"].corr(states["female_wpr"])
    corr_dist_lit_wpr = districts["female_literacy_rate"].corr(districts["female_wpr"])
    corr_grad_wpr = states["graduate_rate"].corr(states["female_wpr"])
    print("\n=== CORRELATION ANALYSIS (Pearson r) ===")
    print(f"State-level Female Literacy vs Female WPR: r = {corr_lit_wpr:.3f}")
    print(f"District-level Female Literacy vs Female WPR: r = {corr_dist_lit_wpr:.3f}")
    print(f"State-level Graduate Rate vs Female WPR: r = {corr_grad_wpr:.3f}")

    # 3. Top & Bottom States by Education-to-Employment Gap Index
    print("\n=== HIGHEST EDUCATION-TO-EMPLOYMENT GAP (High Literacy, Low WPR) ===")
    print(states.sort_values("edu_emp_gap_index", ascending=False)[
        ["state_name", "female_literacy_rate", "female_wpr", "edu_emp_gap_index"]
    ].head(8).to_string(index=False))

    print("\n=== LOWEST GAP / HIGHEST FEMALE WPR RELATIVE TO LITERACY ===")
    print(states.sort_values("edu_emp_gap_index", ascending=True)[
        ["state_name", "female_literacy_rate", "female_wpr", "edu_emp_gap_index"]
    ].head(8).to_string(index=False))

    # Chart 1: Scatter Plot - Female Literacy vs Female WPR (State-level)
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        data=states, x="female_literacy_rate", y="female_wpr",
        size="female_pop", sizes=(40, 500), alpha=0.75, color="#2b5c8f", legend=False, ax=ax
    )
    ax.axvline(states["female_literacy_rate"].mean(), color="gray", linestyle="--", linewidth=1, label="State Mean Literacy")
    ax.axhline(states["female_wpr"].mean(), color="coral", linestyle="--", linewidth=1, label="State Mean Female WPR")
    for _, row in states.iterrows():
        if row["edu_emp_gap_index"] > 1.2 or row["edu_emp_gap_index"] < -1.2 or row["female_pop"] > 4e7:
            ax.text(row["female_literacy_rate"] + 0.4, row["female_wpr"] + 0.4, row["state_name"], fontsize=8)
    ax.set_title("Female Literacy Rate vs. Female Worker Participation Rate (States/UTs, 2011)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Female Literacy Rate (% of Female Population)")
    ax.set_ylabel("Female Worker Participation Rate (% of Female Population)")
    ax.legend(loc="upper left", fontsize=8)
    fig.text(0.01, 0.01, SOURCE_NOTE, fontsize=8, color="gray")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    plt.savefig(os.path.join(FIG_DIR, "01_literacy_vs_wpr_scatter.png"), dpi=150)
    plt.close()

    # Chart 2: Top 10 States with Highest Education-to-Employment Gap
    top_gap = states.sort_values("edu_emp_gap_index", ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(data=top_gap, x="edu_emp_gap_index", y="state_name", color="#d95f02", ax=ax)
    ax.set_title("Top 10 States/UTs with Largest Female Education-to-Employment Gap Index (2011)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Education-to-Employment Gap Index (Standardized Z-Score Difference)")
    ax.set_ylabel("State / Union Territory")
    fig.text(0.01, 0.01, SOURCE_NOTE, fontsize=8, color="gray")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    plt.savefig(os.path.join(FIG_DIR, "02_top10_edu_emp_gap.png"), dpi=150)
    plt.close()

    # Chart 3: Gender Gap in Worker Participation Rate (Top 12 Most Populous States)
    top_pop = states.sort_values("population", ascending=False).head(12)
    melted = top_pop.melt(id_vars="state_name", value_vars=["male_wpr", "female_wpr"], var_name="Gender", value_name="WPR")
    melted["Gender"] = melted["Gender"].replace({"male_wpr": "Male WPR (%)", "female_wpr": "Female WPR (%)"})
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(data=melted, x="WPR", y="state_name", hue="Gender", palette=["#377eb8", "#e41a1c"], ax=ax)
    ax.set_title("Male vs. Female Worker Participation Rate in 12 Most Populous States (2011)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Worker Participation Rate (%)")
    ax.set_ylabel("State")
    fig.text(0.01, 0.01, SOURCE_NOTE, fontsize=8, color="gray")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    plt.savefig(os.path.join(FIG_DIR, "03_gender_wpr_comparison.png"), dpi=150)
    plt.close()

    print(f"\nSaved 3 charts to {FIG_DIR}")


if __name__ == "__main__":
    run_analysis()
