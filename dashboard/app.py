"""
HERPATH INDIA — Understanding the Women's Education-to-Employment Gap Across India
Clean Executive Analytics Dashboard (Census 2011, PLFS 2022-24, AISHE 2021-22)
"""
import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="HERPATH INDIA | Education-to-Employment Gap",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# CLEAN EDITORIAL / BI CSS (No AI-style gradients or clutter)
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    /* Hide Streamlit's default dark top header so HERPATH INDIA is never clipped */
    header[data-testid="stHeader"] {
        display: none;
    }
    .stApp {
        background-color: #FAF7F5;
        color: #292524;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 1.5rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 100%;
    }
    .stApp p, .stApp span, .stApp label, .stApp div[data-testid="stMarkdownContainer"] *,
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
    section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3 {
        color: #292524;
    }
    section[data-testid="stSidebar"] {
        background-color: #F3ECE6;
        border-right: 1px solid #E5DBD3;
    }
    .top-header {
        background-color: #F3ECE6;
        border: 1px solid #E5DBD3;
        border-radius: 10px;
        padding: 1rem 1.25rem;
        margin-bottom: 1rem;
    }
    .top-title {
        font-size: 1.75rem;
        font-weight: 700;
        color: #292524;
        letter-spacing: -0.02em;
        margin: 0;
    }
    .top-sub {
        font-size: 0.92rem;
        color: #57534E;
        margin: 0.2rem 0 0 0;
    }
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E5DBD3;
        border-top: 3px solid #B45309;
        border-radius: 8px;
        padding: 0.9rem 1rem;
        height: 100%;
    }
    .kpi-label {
        font-size: 0.75rem;
        font-weight: 600;
        color: #78716C;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.25rem;
    }
    .kpi-value {
        font-size: 1.55rem;
        font-weight: 700;
        color: #292524;
        line-height: 1.2;
        margin-bottom: 0.2rem;
    }
    .kpi-sub {
        font-size: 0.75rem;
        color: #78716C;
        margin-bottom: 0.3rem;
    }
    .kpi-period {
        font-size: 0.7rem;
        font-weight: 600;
        color: #9A3412;
    }
    .insight-box {
        background: #FFFFFF;
        border: 1px solid #E5DBD3;
        border-left: 4px solid #B45309;
        border-radius: 6px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.65rem;
    }
    .insight-box-teal { border-left-color: #0F766E; }
    .insight-box-coral { border-left-color: #BE123C; }
    .insight-title {
        font-size: 0.9rem;
        font-weight: 700;
        color: #292524;
        margin-bottom: 0.2rem;
    }
    .insight-body {
        font-size: 0.85rem;
        color: #44403C;
        margin: 0;
    }
    /* Clean Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.25rem;
        border-bottom: 1px solid #E5DBD3;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 0.5rem 0.9rem;
        font-size: 0.85rem;
        font-weight: 600;
        color: #57534E;
    }
    .stTabs [aria-selected="true"] {
        color: #9A3412 !important;
        border-bottom: 2px solid #9A3412 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def render_kpi_card(label, value, subtitle, period):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{subtitle}</div>
            <div class="kpi-period">{period}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_fig(fig, height=460):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="Inter, sans-serif", color="#0F172A", size=12),
        title_font=dict(size=14, color="#0F172A"),
        height=height,
        margin=dict(l=16, r=16, t=48, b=16),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(showgrid=True, gridcolor="#F1F5F9", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="#F1F5F9", zeroline=False)
    return fig


# ---------------------------------------------------------
# DATA LOADING
# ---------------------------------------------------------
STATES_PATH = os.path.join("data", "processed", "states_summary.csv")
DISTRICTS_PATH = os.path.join("data", "processed", "districts_cleaned.csv")
PLFS_PATH = os.path.join("data", "external", "plfs_national_trends.csv")
AISHE_PATH = os.path.join("data", "external", "aishe_national_summary.csv")
REPORTING_PERIOD = "Census of India 2011"


@st.cache_data
def load_data():
    states = pd.read_csv(STATES_PATH)
    districts = pd.read_csv(DISTRICTS_PATH)
    plfs = pd.read_csv(PLFS_PATH)
    aishe = pd.read_csv(AISHE_PATH)
    return states, districts, plfs, aishe


states_df, districts_df, plfs_df, aishe_df = load_data()

# ---------------------------------------------------------
# CLEAN HEADER
# ---------------------------------------------------------
st.markdown(
    """
    <div class="top-header">
        <div class="top-title">HERPATH INDIA</div>
        <div class="top-sub">Understanding the Women's Education-to-Employment Gap Across India &nbsp;|&nbsp; Census 2011 · PLFS 2022–24 · AISHE 2021–22</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# SIDEBAR GLOBAL FILTER
# ---------------------------------------------------------
st.sidebar.markdown("### Global Filter")
all_states = sorted(states_df["state_name"].unique())
selected_states = st.sidebar.multiselect(
    "Filter States / UTs (empty = All India):",
    options=all_states,
    default=[],
)
filtered_states = states_df[states_df["state_name"].isin(selected_states)] if selected_states else states_df
filtered_districts = districts_df[districts_df["state_name"].isin(selected_states)] if selected_states else districts_df

# Dynamic Aggregates from raw counts
nat_fem_lit = filtered_states["female_literate"].sum() / filtered_states["female_pop"].sum() * 100
nat_fem_wpr = filtered_states["female_workers"].sum() / filtered_states["female_pop"].sum() * 100
nat_male_wpr = filtered_states["male_workers"].sum() / filtered_states["male_pop"].sum() * 100
nat_grad = filtered_states["edu_graduate"].sum() / filtered_states["edu_total"].sum() * 100
nat_wpr_gap = nat_male_wpr - nat_fem_wpr

# ---------------------------------------------------------
# PROPER HORIZONTAL TABS
# ---------------------------------------------------------
tabs = st.tabs([
    "National Overview",
    "State-wise Analysis",
    "Education-to-Employment Gap",
    "Gender & State Comparison",
    "Education-Level Employment",
    "Rural vs Urban",
    "District Drill-Down",
    "Key Discoveries",
])

# A. NATIONAL OVERVIEW
with tabs[0]:
    st.markdown("##### Historical Baseline (Census of India 2011)")
    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        render_kpi_card(
            "Coverage",
            f"{len(filtered_states)} States/UTs<br><span style='font-size:1.1rem;font-weight:600;'>{len(filtered_districts)} Districts</span>",
            "Geographic Scope",
            "Census of India · 2011",
        )
    with k2:
        render_kpi_card("Female Literacy", f"{nat_fem_lit:.2f}%", "Female Literate / Female Pop", "Census of India · 2011")
    with k3:
        render_kpi_card("Total Graduate Share", f"{nat_grad:.2f}%", "Graduates / Total Edu Pop", "Census of India · 2011")
    with k4:
        render_kpi_card("Female WPR", f"{nat_fem_wpr:.2f}%", "Female Workers / Female Pop", "Census of India · 2011")
    with k5:
        render_kpi_card("WPR Gender Gap", f"{nat_wpr_gap:.2f} pp", f"Male ({nat_male_wpr:.1f}%) − Female ({nat_fem_wpr:.1f}%)", "Census of India · 2011")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("##### Recent Official National Benchmarks (All-India)")
    plfs_23_24 = plfs_df[(plfs_df["year"] == "2023-24") & (plfs_df["sector"] == "All-India")].iloc[0]
    aishe_21_22 = aishe_df.iloc[0]

    r1, r2, r3, r4 = st.columns(4)
    with r1:
        render_kpi_card("Female LFPR", f"{plfs_23_24['female_lfpr']:.1f}%", "Age 15+, Usual Status (ps+ss)", "MoSPI PLFS · 2023–24")
    with r2:
        render_kpi_card("Female WPR", f"{plfs_23_24['female_wpr']:.1f}%", "Age 15+, Usual Status (ps+ss)", "MoSPI PLFS · 2023–24")
    with r3:
        render_kpi_card("Female Higher Ed GER", f"{aishe_21_22['ger_female']:.1f}%", "Age 18–23 Gross Enrolment Ratio", "AISHE · 2021–22")
    with r4:
        render_kpi_card("Higher Ed GPI", f"{aishe_21_22['gpi']:.2f}", "Gender Parity Index (>1.0 = Female Lead)", "AISHE · 2021–22")

    st.markdown("<br>", unsafe_allow_html=True)
    corr_lit = states_df["female_literacy_rate"].corr(states_df["female_wpr"])
    st.markdown(
        f"""
        <div class="insight-box">
            <div class="insight-title">What do these numbers tell us?</div>
            <p class="insight-body">
                Across the selected region ({len(filtered_states)} States/UTs, {len(filtered_districts)} districts in Census 2011),
                female literacy is <b>{nat_fem_lit:.2f}%</b> while Female WPR is <b>{nat_fem_wpr:.2f}%</b>—trailing Male WPR (<b>{nat_male_wpr:.2f}%</b>)
                by <b>{nat_wpr_gap:.2f} percentage points</b>. Across all 35 States/UTs, female literacy and female WPR show a negative correlation
                (<b>r = {corr_lit:.3f}</b>), showing that educational gains alone have not translated into proportional workforce participation.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# B. STATE-WISE ANALYSIS
with tabs[1]:
    metric_options = {
        "Female Literacy Rate (%)": "female_literacy_rate",
        "Total Graduate Share (%)": "graduate_rate",
        "Female WPR (%)": "female_wpr",
        "Male WPR (%)": "male_wpr",
        "WPR Gender Gap (pp)": "wpr_gender_gap",
        "Education-to-Employment Gap Index": "edu_emp_gap_index",
    }
    col_m1, col_m2 = st.columns([2, 1])
    selected_metric_label = col_m1.selectbox("Select Indicator:", list(metric_options.keys()))
    sort_order = col_m2.radio("Sort Order:", ["Highest to Lowest", "Lowest to Highest"], horizontal=True)
    metric_col = metric_options[selected_metric_label]

    ranked_df = filtered_states.sort_values(metric_col, ascending=(sort_order == "Lowest to Highest"))
    fig_rank = px.bar(
        ranked_df,
        x=metric_col,
        y="state_name",
        orientation="h",
        color=metric_col,
        color_continuous_scale="Blues" if "Literacy" in selected_metric_label or "Graduate" in selected_metric_label else "Teal",
        title=f"{selected_metric_label} by State/UT ({REPORTING_PERIOD})",
        labels={metric_col: selected_metric_label, "state_name": "State / UT"},
    )
    fig_rank.update_layout(yaxis={"categoryorder": "total ascending" if sort_order == "Highest to Lowest" else "total descending"})
    st.plotly_chart(style_fig(fig_rank, height=720), use_container_width=True)

    st.download_button(
        label="Download Filtered State-Wise Data (CSV)",
        data=ranked_df.to_csv(index=False).encode("utf-8"),
        file_name="herpath_india_states_filtered.csv",
        mime="text/csv",
    )

# C. EDUCATION-TO-EMPLOYMENT GAP
with tabs[2]:
    x_choice = st.radio(
        "Select Education Indicator (X-Axis):",
        ["Female Literacy Rate (%)", "Total Graduate Share (%)"],
        horizontal=True,
    )
    x_col = "female_literacy_rate" if "Literacy" in x_choice else "graduate_rate"
    x_mean = states_df[x_col].mean()
    y_mean = states_df["female_wpr"].mean()
    r_val = filtered_states[x_col].corr(filtered_states["female_wpr"]) if len(filtered_states) > 2 else float("nan")

    def assign_quadrant(row):
        if row[x_col] >= x_mean and row["female_wpr"] >= y_mean:
            return "1. High Edu & High WPR"
        elif row[x_col] >= x_mean and row["female_wpr"] < y_mean:
            return "2. High Edu & Low WPR (Gap)"
        elif row[x_col] < x_mean and row["female_wpr"] >= y_mean:
            return "3. Low Edu & High WPR"
        return "4. Low Edu & Low WPR"

    plot_df = filtered_states.copy()
    plot_df["Quadrant"] = plot_df.apply(assign_quadrant, axis=1)

    fig_scatter = px.scatter(
        plot_df,
        x=x_col,
        y="female_wpr",
        size="female_pop",
        color="Quadrant",
        color_discrete_map={
            "1. High Edu & High WPR": "#0F766E",
            "2. High Edu & Low WPR (Gap)": "#E11D48",
            "3. Low Edu & High WPR": "#D97706",
            "4. Low Edu & Low WPR": "#3730A3",
        },
        hover_name="state_name",
        hover_data={
            "female_literacy_rate": ":.2f",
            "graduate_rate": ":.2f",
            "female_wpr": ":.2f",
            "edu_emp_gap_index": ":.3f",
            "female_pop": ":,",
        },
        title=f"{x_choice} vs. Female WPR (Pearson r = {r_val:.3f}, {REPORTING_PERIOD})",
        labels={x_col: x_choice, "female_wpr": "Female WPR (%)"},
    )
    fig_scatter.add_vline(x=x_mean, line_dash="dash", line_color="#64748B", annotation_text=f"Mean: {x_mean:.1f}%")
    fig_scatter.add_hline(y=y_mean, line_dash="dash", line_color="#E11D48", annotation_text=f"Mean: {y_mean:.1f}%")
    st.plotly_chart(style_fig(fig_scatter, height=500), use_container_width=True)

    with st.expander("Methodology & Gap Index Audit (Project-Developed Indicator)"):
        st.markdown(
            """
            - **Quadrant Thresholds:** Defined using the **all-India state mean** for the selected education indicator and Female WPR (*project-developed analytical thresholds*, not official government classifications).
            - **Gap Index Formula:** `Gap Index = Z(Female Literacy Rate) - Z(Female WPR)`
              - **Positive (> 0):** Female literacy is higher relative to the state average than Female WPR is (larger mismatch).
              - **Negative (< 0):** Female WPR is higher relative to the state average than Female Literacy is.
            """
        )

    st.markdown("##### States with Largest Education-to-Employment Mismatch")
    top_mismatch = filtered_states.sort_values("edu_emp_gap_index", ascending=False).head(8).copy()
    top_mismatch["Why Highlighted"] = top_mismatch.apply(
        lambda r: f"Female literacy ({r['female_literacy_rate']:.1f}%) > mean ({states_df['female_literacy_rate'].mean():.1f}%), while Female WPR ({r['female_wpr']:.1f}%) < mean ({y_mean:.1f}%).",
        axis=1,
    )
    st.dataframe(
        top_mismatch[["state_name", "female_literacy_rate", "female_wpr", "edu_emp_gap_index", "Why Highlighted"]],
        use_container_width=True,
        hide_index=True,
    )

# D. GENDER & STATE COMPARISON
with tabs[3]:
    col_s1, col_s2 = st.columns(2)
    state_a = col_s1.selectbox("Select State A:", all_states, index=all_states.index("Kerala") if "Kerala" in all_states else 0)
    state_b = col_s2.selectbox("Select State B:", all_states, index=all_states.index("Bihar") if "Bihar" in all_states else 1)

    comp_two = states_df[states_df["state_name"].isin([state_a, state_b])]
    melted_two = comp_two.melt(
        id_vars="state_name",
        value_vars=["female_literacy_rate", "graduate_rate", "female_wpr", "male_wpr", "wpr_gender_gap"],
        var_name="Indicator",
        value_name="Value",
    )
    melted_two["Indicator"] = melted_two["Indicator"].replace({
        "female_literacy_rate": "Female Literacy (%)",
        "graduate_rate": "Total Graduate Share (%)",
        "female_wpr": "Female WPR (%)",
        "male_wpr": "Male WPR (%)",
        "wpr_gender_gap": "WPR Gender Gap (pp)",
    })
    fig_two = px.bar(
        melted_two,
        x="Indicator",
        y="Value",
        color="state_name",
        barmode="group",
        color_discrete_sequence=["#3730A3", "#0F766E"],
        title=f"{state_a} vs. {state_b} ({REPORTING_PERIOD})",
    )
    st.plotly_chart(style_fig(fig_two, height=440), use_container_width=True)

    row_a = states_df[states_df["state_name"] == state_a].iloc[0]
    row_b = states_df[states_df["state_name"] == state_b].iloc[0]
    st.markdown(
        f"""
        <div class="insight-box insight-box-teal">
            <div class="insight-title">Comparison Summary: {state_a} vs. {state_b}</div>
            <p class="insight-body">
                <b>{state_a}</b> records a female literacy rate of <b>{row_a['female_literacy_rate']:.2f}%</b> and Female WPR of <b>{row_a['female_wpr']:.2f}%</b>
                (Gap Index: <code>{row_a['edu_emp_gap_index']:.3f}</code>), whereas <b>{state_b}</b> records <b>{row_b['female_literacy_rate']:.2f}%</b>
                female literacy and <b>{row_b['female_wpr']:.2f}%</b> Female WPR (Gap Index: <code>{row_b['edu_emp_gap_index']:.3f}</code>).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# E. EDUCATION-LEVEL EMPLOYMENT
with tabs[4]:
    st.warning(
        "**Data Coverage Limitation:** The verified Census 2011 district-level summary provides total education attainment counts "
        "(`Below Primary`, `Primary`, `Middle`, `Secondary`, `Higher`, `Graduate`) and gender-disaggregated total workers, "
        "but **does not cross-tabulate** employment/WPR/LFPR by educational qualification and gender. To avoid fabricating categories, "
        "this module is scoped for future integration with **MoSPI PLFS microdata**."
    )

# F. RURAL VS URBAN
with tabs[5]:
    st.caption("Source: MoSPI Periodic Labour Force Survey (PLFS 2022–23 & 2023–24), Age 15+, Usual Status (ps+ss)")
    ru_df = plfs_df[plfs_df["sector"].isin(["Rural", "Urban"])]
    col_ru1, col_ru2 = st.columns(2)
    with col_ru1:
        fig_lfpr = px.bar(
            ru_df,
            x="year",
            y="female_lfpr",
            color="sector",
            barmode="group",
            color_discrete_map={"Rural": "#0F766E", "Urban": "#3730A3"},
            title="Female LFPR: Rural vs. Urban (%)",
            labels={"year": "Survey Year", "female_lfpr": "Female LFPR (%)", "sector": "Sector"},
            text_auto=True,
        )
        st.plotly_chart(style_fig(fig_lfpr, height=400), use_container_width=True)
    with col_ru2:
        fig_wpr = px.bar(
            ru_df,
            x="year",
            y="female_wpr",
            color="sector",
            barmode="group",
            color_discrete_map={"Rural": "#0F766E", "Urban": "#3730A3"},
            title="Female WPR: Rural vs. Urban (%)",
            labels={"year": "Survey Year", "female_wpr": "Female WPR (%)", "sector": "Sector"},
            text_auto=True,
        )
        st.plotly_chart(style_fig(fig_wpr, height=400), use_container_width=True)

    st.markdown(
        """
        <div class="insight-box insight-box-teal">
            <div class="insight-title">Rural–Urban Divide (PLFS 2023–24)</div>
            <p class="insight-body">
                In PLFS 2023–24, Rural Female WPR (<b>45.6%</b>) is <b>19.1 percentage points higher</b> than Urban Female WPR (<b>26.5%</b>).
                Both sectors improved from 2022–23 (Rural: 40.7% → 45.6%; Urban: 23.5% → 26.5%), yet urban women's formal workforce participation remains substantially lower.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# G. DISTRICT DRILL-DOWN
with tabs[6]:
    col_d1, col_d2 = st.columns([1, 2])
    drill_state = col_d1.selectbox("Filter by State/UT:", ["All States/UTs"] + all_states)
    search_q = col_d2.text_input("Search District Name:", placeholder="e.g., Kozhikode, Pune, Patna...")

    dist_view = districts_df.copy()
    if drill_state != "All States/UTs":
        dist_view = dist_view[dist_view["state_name"] == drill_state]
    if search_q.strip():
        dist_view = dist_view[dist_view["district_name"].str.contains(search_q.strip(), case=False, na=False)]

    st.dataframe(
        dist_view[[
            "state_name", "district_name", "female_pop", "female_literacy_rate",
            "female_wpr", "male_wpr", "wpr_gender_gap", "graduate_rate"
        ]].sort_values("wpr_gender_gap", ascending=False),
        use_container_width=True,
        hide_index=True,
    )

    top_dist_gap = dist_view.sort_values("wpr_gender_gap", ascending=False).head(15)
    fig_dist = px.bar(
        top_dist_gap,
        x="wpr_gender_gap",
        y="district_name",
        color="state_name",
        orientation="h",
        title=f"Top 15 Districts with Largest Male–Female WPR Gender Gap ({REPORTING_PERIOD})",
        labels={"wpr_gender_gap": "WPR Gender Gap (pp)", "district_name": "District"},
    )
    fig_dist.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(style_fig(fig_dist, height=460), use_container_width=True)

    st.download_button(
        label="Download Filtered District Data (CSV)",
        data=dist_view.to_csv(index=False).encode("utf-8"),
        file_name="herpath_india_districts_filtered.csv",
        mime="text/csv",
    )

# H. KEY DISCOVERIES
with tabs[7]:
    max_lit = states_df.loc[states_df["female_literacy_rate"].idxmax()]
    min_wpr = states_df.loc[states_df["female_wpr"].idxmin()]
    max_wpr = states_df.loc[states_df["female_wpr"].idxmax()]
    max_gap = states_df.loc[states_df["wpr_gender_gap"].idxmax()]
    max_edu_gap = states_df.loc[states_df["edu_emp_gap_index"].idxmax()]
    corr_grad = states_df["graduate_rate"].corr(states_df["female_wpr"])

    cards = [
        ("Highest Female Literacy (Census 2011)", f"{max_lit['state_name']} leads at {max_lit['female_literacy_rate']:.2f}%, yet its Female WPR is only {max_lit['female_wpr']:.2f}%.", "insight-box"),
        ("Lowest Female WPR (Census 2011)", f"{min_wpr['state_name']} records the lowest Female WPR at {min_wpr['female_wpr']:.2f}%, despite {min_wpr['female_literacy_rate']:.2f}% female literacy.", "insight-box insight-box-coral"),
        ("Highest Female WPR (Census 2011)", f"{max_wpr['state_name']} has the highest Female WPR at {max_wpr['female_wpr']:.2f}%, with {max_wpr['agri_worker_share']:.2f}% of its workforce in agriculture.", "insight-box insight-box-teal"),
        ("Largest WPR Gender Gap (Census 2011)", f"{max_gap['state_name']} shows the widest male–female WPR gap at {max_gap['wpr_gender_gap']:.2f} percentage points.", "insight-box insight-box-coral"),
        ("Widest Education-to-Employment Gap (Census 2011)", f"{max_edu_gap['state_name']} has the highest Gap Index ({max_edu_gap['edu_emp_gap_index']:.3f}), pairing {max_edu_gap['female_literacy_rate']:.2f}% literacy with {max_edu_gap['female_wpr']:.2f}% WPR.", "insight-box"),
        ("Graduate Share vs. Female WPR (Census 2011)", f"Across all 35 States/UTs, total graduate share and Female WPR are negatively correlated (r = {corr_grad:.3f}), highlighting the formal-sector transition bottleneck.", "insight-box insight-box-teal"),
    ]
    for title, body, cls in cards:
        st.markdown(f'<div class="{cls}"><div class="insight-title">{title}</div><p class="insight-body">{body}</p></div>', unsafe_allow_html=True)

    st.markdown("##### Where Does the Education-to-Employment Gap Need Attention?")
    st.markdown(
        """
        - **High-Education, Low-WPR States:** Kerala, NCT of Delhi, and Goa show strong educational attainment but low formal workforce participation.
        - **Higher Education Parity vs. Urban Employment Gap:** Nationally, women achieved **1.01 Gender Parity (GPI)** in higher education (AISHE 2021–22), yet Urban Female WPR stands at **26.5%** (PLFS 2023–24).
        - **Actionable Priorities:** Expand formal-sector, flexible/remote jobs, safe transport, and childcare in urban/high-literacy regions, alongside non-farm value-added livelihoods in agricultural states.
        """
    )
