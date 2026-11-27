
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
from html import escape


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="VIIRS | Clustering Analysis",
    page_icon="🌍",
    layout="wide"
)


# =========================================================
# 2. PROJECT PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data_"

RESULTS_PATH = DATA_DIR / "VIIRS_KMeans_Results.csv"
COMPARISON_PATH = DATA_DIR / "VIIRS_Model_Comparison.csv"


# =========================================================
# 3. DESIGN SYSTEM
# =========================================================

BG = "#0B1018"
CARD = "#131C29"
SURFACE = "#202C3A"
BORDER = "#293747"

GOLD = "#D6B779"
GOLD_LIGHT = "#E9D5A5"
LAVENDER = "#9583B8"
GREEN = "#789B91"

TEXT = "#DCE4ED"
MUTED = "#8997A8"

CLUSTER_COLORS = {
    "Cluster 1": LAVENDER,
    "Cluster 2": GOLD,
    "Cluster 3": GREEN
}


# =========================================================
# 4. CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600&display=swap'
);

.stApp {
    background-color: #0B1018;
    color: #DCE4ED;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

[data-testid="stSidebar"] {
    background-color: #0D1520;
    border-right: 1px solid #293747;
}

[data-testid="stSidebar"] * {
    color: #DCE4ED;
}

h1, h2, h3 {
    color: #DCE4ED !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* HERO */

.hero {
    background:
        radial-gradient(
            circle at 90% 15%,
            rgba(149,131,184,0.15),
            transparent 35%
        ),
        linear-gradient(
            115deg,
            #172333,
            #131C29 60%,
            #202033
        );
    border: 1px solid #344052;
    border-radius: 18px;
    padding: 46px 48px;
    margin-bottom: 32px;
}

.hero-eyebrow {
    color: #D6B779;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 18px;
}

.hero-title {
    color: #F0F2F5;
    font-family: 'Playfair Display', serif;
    font-size: 45px;
    font-weight: 600;
    line-height: 1.2;
    margin-bottom: 15px;
}

.hero-description {
    color: #A5B0BF;
    font-size: 14px;
    line-height: 1.9;
    max-width: 780px;
}

/* SECTION HEADINGS */

.section-heading {
    color: #E5E9EF;
    font-size: 19px;
    font-weight: 600;
    margin-top: 35px;
    margin-bottom: 6px;
}

.section-caption {
    color: #8997A8;
    font-size: 12px;
    line-height: 1.7;
    margin-bottom: 18px;
}

/* METRIC CARDS */

.metric-card {
    background: linear-gradient(
        145deg,
        #172333,
        #131C29
    );
    border: 1px solid #293747;
    border-radius: 14px;
    padding: 22px 23px;
    min-height: 125px;
}

.metric-label {
    color: #8997A8;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 13px;
}

.metric-value {
    color: #E9D5A5;
    font-size: 29px;
    font-weight: 600;
    line-height: 1.2;
}

.metric-note {
    color: #8997A8;
    font-size: 11px;
    margin-top: 9px;
}

/* INFORMATION PANELS */

.info-panel {
    background: #131C29;
    border: 1px solid #293747;
    border-radius: 13px;
    padding: 23px 26px;
    margin-top: 15px;
    margin-bottom: 18px;
}

.info-heading {
    color: #D6B779;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 13px;
}

.info-text {
    color: #AAB5C3;
    font-size: 13px;
    line-height: 1.9;
}

/* TABLE */

.custom-table-wrapper {
    width: 100%;
    overflow-x: auto;
    border: 1px solid #293747;
    border-radius: 12px;
    background: #131C29;
    margin-top: 12px;
}

.custom-table {
    width: 100%;
    border-collapse: collapse;
    font-family: 'DM Sans', sans-serif;
    font-size: 12px;
}

.custom-table th {
    background: #202C3A;
    color: #D6B779;
    font-weight: 600;
    text-align: left;
    padding: 15px 17px;
    border-bottom: 1px solid #344052;
    white-space: nowrap;
}

.custom-table td {
    background: #131C29;
    color: #DCE4ED;
    padding: 14px 17px;
    border-bottom: 1px solid #293747;
    white-space: nowrap;
}

.custom-table tr:last-child td {
    border-bottom: none;
}

.custom-table tr:hover td {
    background: #192536;
}

/* PLOTLY */

.stPlotlyChart {
    background: #131C29;
    border: 1px solid #293747;
    border-radius: 13px;
    padding: 7px;
}

/* DIVIDER */

hr {
    border-color: #293747 !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #657386;
    font-size: 10px;
    letter-spacing: 1.5px;
    padding-top: 35px;
    margin-top: 48px;
    border-top: 1px solid #293747;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 5. DATA LOADING
# =========================================================

@st.cache_data
def load_data():

    results = pd.read_csv(RESULTS_PATH)
    comparison = pd.read_csv(COMPARISON_PATH)

    return results, comparison


if not RESULTS_PATH.exists():
    st.error(
        "VIIRS_KMeans_Results.csv was not found "
        "inside the data_ folder."
    )
    st.stop()

if not COMPARISON_PATH.exists():
    st.error(
        "VIIRS_Model_Comparison.csv was not found "
        "inside the data_ folder."
    )
    st.stop()

try:
    results, comparison = load_data()

except Exception as error:
    st.error(f"Could not load data: {error}")
    st.stop()


# =========================================================
# 6. DATA VALIDATION
# =========================================================

required_columns = [
    "longitude",
    "latitude",
    "average",
    "log_radiance",
    "Cluster"
]

missing_columns = [
    column for column in required_columns
    if column not in results.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()


comparison_columns = [
    "Algorithm",
    "Silhouette Score",
    "Davies-Bouldin Index",
    "Calinski-Harabasz Score"
]

missing_comparison = [
    column for column in comparison_columns
    if column not in comparison.columns
]

if missing_comparison:
    st.error(
        f"Missing comparison columns: {missing_comparison}"
    )
    st.stop()


for column in [
    "longitude",
    "latitude",
    "average",
    "log_radiance",
    "Cluster"
]:
    results[column] = pd.to_numeric(
        results[column],
        errors="coerce"
    )

for column in comparison_columns[1:]:
    comparison[column] = pd.to_numeric(
        comparison[column],
        errors="coerce"
    )

results = results.replace(
    [np.inf, -np.inf],
    np.nan
)

results = results.dropna(
    subset=required_columns
).copy()

comparison = comparison.dropna(
    subset=comparison_columns
).copy()

if results.empty or comparison.empty:
    st.error("The datasets contain no valid observations.")
    st.stop()

results["Cluster"] = results["Cluster"].astype(int)

results["Cluster Label"] = (
    "Cluster " +
    (results["Cluster"] + 1).astype(str)
)

cluster_labels = sorted(
    results["Cluster Label"].unique(),
    key=lambda value: int(value.split()[-1])
)


# =========================================================
# 7. PLOTLY STYLE FUNCTION
# =========================================================

def style_chart(fig, height=400):

    fig.update_layout(
        height=height,

        paper_bgcolor=CARD,
        plot_bgcolor=CARD,

        font=dict(
            family="DM Sans, sans-serif",
            color=TEXT,
            size=11
        ),

        title_font=dict(
            color=TEXT,
            size=15
        ),

        margin=dict(
            l=45,
            r=30,
            t=65,
            b=45
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=MUTED),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),

        xaxis=dict(
            gridcolor=BORDER,
            zerolinecolor=BORDER,
            linecolor=BORDER,
            tickfont=dict(color=MUTED)
        ),

        yaxis=dict(
            gridcolor=BORDER,
            zerolinecolor=BORDER,
            linecolor=BORDER,
            tickfont=dict(color=MUTED)
        ),

        hoverlabel=dict(
            bgcolor=SURFACE,
            bordercolor=GOLD,
            font=dict(color=TEXT)
        )
    )

    return fig


# =========================================================
# 8. CUSTOM HTML TABLE FUNCTION
# =========================================================

def render_table(dataframe, formats=None):

    formats = formats or {}

    headers = "".join(
        f"<th>{escape(str(column))}</th>"
        for column in dataframe.columns
    )

    rows = []

    for _, row in dataframe.iterrows():

        cells = []

        for column in dataframe.columns:

            value = row[column]

            if pd.isna(value):
                formatted = "—"

            elif column in formats:
                formatted = formats[column](value)

            else:
                formatted = str(value)

            cells.append(
                f"<td>{escape(str(formatted))}</td>"
            )

        rows.append(
            "<tr>" + "".join(cells) + "</tr>"
        )

    table_html = f"""
    <div class="custom-table-wrapper">
        <table class="custom-table">
            <thead>
                <tr>{headers}</tr>
            </thead>
            <tbody>
                {''.join(rows)}
            </tbody>
        </table>
    </div>
    """

    st.html(table_html)


# =========================================================
# 9. HERO SECTION
# =========================================================

st.html("""
<div class="hero">

    <div class="hero-eyebrow">
        VIIRS NIGHTTIME LIGHTS · UNSUPERVISED LEARNING
    </div>

    <div class="hero-title">
        Clustering Analysis
    </div>

    <div class="hero-description">
        Exploring global patterns in nighttime light intensity
        through unsupervised machine learning. This analysis
        examines how geographical position and radiance
        characteristics shape the identified clusters.
    </div>

</div>
""")



# =========================================================
# GENERAL CLUSTERING OVERVIEW
# =========================================================

st.html("""
<div class="section-heading">
    General Clustering Overview
</div>

<div class="section-caption">
    Understanding the purpose, methods and features used
    in the VIIRS clustering analysis
</div>

<div class="info-panel">

    <div class="info-heading">
        WHAT IS CLUSTERING?
    </div>

    <div class="info-text">
        Clustering is an unsupervised machine learning
        technique that groups observations based on
        similarities in their characteristics. It helps
        identify hidden patterns in data without using
        predefined categories or labels.
    </div>

</div>
""")

overview_col1, overview_col2 = st.columns(2, gap="large")

with overview_col1:

    st.html("""
    <div class="info-panel" style="height: 100%;">

        <div class="info-heading">
            ANALYSIS OBJECTIVE
        </div>

        <div class="info-text">
            The objective is to identify spatial patterns
            in global nighttime lights using VIIRS data.
            The analysis combines geographical position
            and nighttime radiance to group observations
            with similar characteristics.
        </div>

    </div>
    """)

with overview_col2:

    st.html("""
    <div class="info-panel" style="height: 100%;">

        <div class="info-heading">
            INPUT FEATURES
        </div>

        <div class="info-text">
            Four transformed features were used for
            clustering:

            <br><br>
            <b style="color:#D6B779;">01</b>
            Geographic X coordinate

            <br>
            <b style="color:#D6B779;">02</b>
            Geographic Y coordinate

            <br>
            <b style="color:#D6B779;">03</b>
            Geographic Z coordinate

            <br>
            <b style="color:#D6B779;">04</b>
            Log-transformed radiance
        </div>

    </div>
    """)

st.html("""
<div class="info-panel">

    <div class="info-heading">
        CLUSTERING ALGORITHMS
    </div>

    <div class="info-text">

        <b style="color:#9583B8;">K-Means</b>
        — Groups observations around cluster centres.

        <br><br>

        <b style="color:#D6B779;">DBSCAN</b>
        — Identifies groups based on data density
        and detects noise observations.

        <br><br>

        <b style="color:#789B91;">Agglomerative Clustering</b>
        — Builds groups through a hierarchical
        merging process.

    </div>

</div>
""")


# =========================================================
# 10. SUMMARY METRICS
# =========================================================

observation_count = len(results)
cluster_count = results["Cluster"].nunique()
algorithm_count = len(comparison)

best_silhouette = comparison["Silhouette Score"].max()

col1, col2, col3, col4 = st.columns(4)

metric_items = [
    (
        col1,
        "OBSERVATIONS",
        f"{observation_count:,}",
        "Processed VIIRS records"
    ),
    (
        col2,
        "CLUSTERS",
        str(cluster_count),
        "K-Means groups"
    ),
    (
        col3,
        "ALGORITHMS",
        str(algorithm_count),
        "Models evaluated"
    ),
    (
        col4,
        "BEST SILHOUETTE",
        f"{best_silhouette:.4f}",
        "Among compared models"
    )
]

for column, label, value, note in metric_items:

    with column:

        st.html(f"""
        <div class="metric-card">

            <div class="metric-label">{label}</div>

            <div class="metric-value">{value}</div>

            <div class="metric-note">{note}</div>

        </div>
        """)


# =========================================================
# 11. CLUSTER DISTRIBUTION
# =========================================================

st.html("""
<div class="section-heading">
    01 — Cluster Distribution
</div>

<div class="section-caption">
    Number and percentage of observations assigned to each group
</div>
""")

cluster_counts = (
    results["Cluster Label"]
    .value_counts()
    .reindex(cluster_labels)
    .fillna(0)
    .reset_index()
)

cluster_counts.columns = [
    "Cluster",
    "Observations"
]

cluster_counts["Percentage"] = (
    cluster_counts["Observations"]
    / observation_count * 100
)

fig_distribution = go.Figure()

fig_distribution.add_trace(go.Bar(
    x=cluster_counts["Observations"],
    y=cluster_counts["Cluster"],

    orientation="h",

    marker=dict(
        color=[
            CLUSTER_COLORS.get(cluster, GOLD)
            for cluster in cluster_counts["Cluster"]
        ],
        line=dict(
            color="#293747",
            width=1
        )
    ),

    text=[
        f"{value:,.0f}  ·  {percentage:.1f}%"
        for value, percentage in zip(
            cluster_counts["Observations"],
            cluster_counts["Percentage"]
        )
    ],

    textposition="outside",
    textfont=dict(
        color=TEXT,
        size=11
    ),

    cliponaxis=False,

    hovertemplate=(
        "%{y}<br>"
        "Observations: %{x:,.0f}<extra></extra>"
    )
))

fig_distribution.update_layout(
    title="Distribution of K-Means Clusters",
    xaxis_title="Number of Observations",
    yaxis_title="",
    showlegend=False,
    height=350
)

fig_distribution.update_xaxes(
    rangemode="tozero"
)

fig_distribution = style_chart(
    fig_distribution,
    350
)

st.plotly_chart(
    fig_distribution,
    width="stretch",
    config={"displayModeBar": False}
)


# =========================================================
# 12. GLOBAL CLUSTER GEOGRAPHY
# =========================================================

st.html("""
<div class="section-heading">
    02 — Global Cluster Geography
</div>

<div class="section-caption">
    Spatial distribution of observations across the three clusters
</div>
""")

map_sample = results.sample(
    n=min(15000, len(results)),
    random_state=42
)

fig_map = px.scatter_geo(
    map_sample,

    lat="latitude",
    lon="longitude",

    color="Cluster Label",

    category_orders={
        "Cluster Label": cluster_labels
    },

    color_discrete_map=CLUSTER_COLORS,

    hover_data={
        "longitude": ":.2f",
        "latitude": ":.2f",
        "average": ":.4f",
        "Cluster Label": True
    },

    projection="natural earth",
    opacity=0.75
)

fig_map.update_traces(
    marker=dict(size=2.4)
)

fig_map.update_geos(
    showland=True,
    landcolor="#172333",

    showocean=True,
    oceancolor=BG,

    showcountries=True,
    countrycolor="#344052",

    showcoastlines=True,
    coastlinecolor="#526071",

    showframe=False,
    bgcolor=CARD,

    lataxis_showgrid=True,
    lonaxis_showgrid=True,

    lataxis_gridcolor=BORDER,
    lonaxis_gridcolor=BORDER
)

fig_map.update_layout(
    title="Global Distribution of K-Means Clusters",

    legend_title_text="Cluster",

    height=570,

    paper_bgcolor=CARD,
    plot_bgcolor=CARD,

    margin=dict(
        l=10,
        r=10,
        t=55,
        b=10
    ),

    font=dict(color=TEXT)
)

st.plotly_chart(
    fig_map,
    width="stretch",
    config={"displayModeBar": False}
)

st.html("""
<div class="info-panel">

    <div class="info-heading">
        GEOGRAPHICAL INTERPRETATION
    </div>

    <div class="info-text">
        Each point represents a sampled VIIRS observation.
        Different colours identify the cluster assigned by
        the K-Means algorithm. The map illustrates the
        geographical distribution of the resulting groups.
    </div>

</div>
""")


# =========================================================
# 13. CLUSTER PROFILES
# =========================================================

st.html("""
<div class="section-heading">
    03 — Cluster Profiles
</div>

<div class="section-caption">
    Statistical characteristics of each identified cluster
</div>
""")

profile = (
    results.groupby("Cluster Label")
    .agg(
        Observations=("average", "count"),
        Mean_Radiance=("average", "mean"),
        Median_Radiance=("average", "median"),
        Mean_Log_Radiance=("log_radiance", "mean")
    )
    .reindex(cluster_labels)
    .reset_index()
)

profile["Share (%)"] = (
    profile["Observations"]
    / observation_count * 100
)

display_profile = profile.rename(columns={
    "Cluster Label": "Cluster",
    "Mean_Radiance": "Mean Radiance",
    "Median_Radiance": "Median Radiance",
    "Mean_Log_Radiance": "Mean Log Radiance"
})

render_table(
    display_profile,

    {
        "Observations": lambda x: f"{x:,.0f}",
        "Mean Radiance": lambda x: f"{x:.4f}",
        "Median Radiance": lambda x: f"{x:.4f}",
        "Mean Log Radiance": lambda x: f"{x:.4f}",
        "Share (%)": lambda x: f"{x:.2f}%"
    }
)


# =========================================================
# 14. GROUPED BAR CHART — RADIANCE COMPARISON
# =========================================================

st.html("""
<div class="section-heading">
    04 — Radiance Comparison
</div>

<div class="section-caption">
    Comparing mean and median log-transformed radiance across clusters
</div>
""")

fig_radiance = go.Figure()

fig_radiance.add_trace(go.Bar(
    name="Mean Log Radiance",

    x=profile["Cluster Label"],
    y=profile["Mean_Log_Radiance"],

    marker_color=GOLD,

    marker_line=dict(
        color=GOLD_LIGHT,
        width=1
    ),

    hovertemplate=(
        "%{x}<br>"
        "Mean: %{y:.4f}<extra></extra>"
    )
))

median_log = (
    results.groupby("Cluster Label")["log_radiance"]
    .median()
    .reindex(cluster_labels)
)

fig_radiance.add_trace(go.Bar(
    name="Median Log Radiance",

    x=median_log.index,
    y=median_log.values,

    marker_color=LAVENDER,

    marker_line=dict(
        color="#B5A5D2",
        width=1
    ),

    hovertemplate=(
        "%{x}<br>"
        "Median: %{y:.4f}<extra></extra>"
    )
))

fig_radiance.update_layout(
    title="Mean vs Median Log Radiance",

    xaxis_title="Cluster",
    yaxis_title="Log Radiance",

    barmode="group",
    bargap=0.28,
    bargroupgap=0.12,

    height=400
)

fig_radiance = style_chart(
    fig_radiance,
    400
)

st.plotly_chart(
    fig_radiance,
    width="stretch",
    config={"displayModeBar": False}
)


# =========================================================
# 15. BOX PLOT — RADIANCE DISTRIBUTION
# =========================================================

st.html("""
<div class="section-heading">
    05 — Radiance Distribution
</div>

<div class="section-caption">
    Distribution and variation of log-transformed radiance within each cluster
</div>
""")

box_sample_parts = []

for cluster in cluster_labels:

    cluster_data = results[
        results["Cluster Label"] == cluster
    ]

    box_sample_parts.append(
        cluster_data.sample(
            n=min(4000, len(cluster_data)),
            random_state=42
        )
    )

box_sample = pd.concat(
    box_sample_parts,
    ignore_index=True
)

fig_box = go.Figure()

for cluster in cluster_labels:

    cluster_values = box_sample.loc[
        box_sample["Cluster Label"] == cluster,
        "log_radiance"
    ]

    fig_box.add_trace(go.Box(
        y=cluster_values,

        name=cluster,

        marker=dict(
            color=CLUSTER_COLORS.get(cluster, GOLD),
            size=3,
            opacity=0.55
        ),

        line=dict(
            color=CLUSTER_COLORS.get(cluster, GOLD),
            width=2
        ),

        fillcolor=CLUSTER_COLORS.get(cluster, GOLD),

        boxmean=True,

        boxpoints="outliers",

        hovertemplate=(
            f"{cluster}<br>"
            "Log Radiance: %{y:.4f}<extra></extra>"
        )
    ))

fig_box.update_layout(
    title="Log Radiance Distribution by Cluster",

    xaxis_title="Cluster",
    yaxis_title="Log Radiance",

    showlegend=False,

    height=430
)

fig_box = style_chart(
    fig_box,
    430
)

st.plotly_chart(
    fig_box,
    width="stretch",
    config={"displayModeBar": False}
)


# =========================================================
# 16. MODEL COMPARISON TABLE
# =========================================================

st.html("""
<div class="section-heading">
    06 — Model Comparison
</div>

<div class="section-caption">
    Evaluation of K-Means, DBSCAN and Agglomerative Clustering
</div>
""")

render_table(
    comparison,

    {
        "Silhouette Score": lambda x: f"{x:.4f}",
        "Davies-Bouldin Index": lambda x: f"{x:.4f}",
        "Calinski-Harabasz Score": lambda x: f"{x:,.2f}"
    }
)


# =========================================================
# 17. SILHOUETTE SCORE — HORIZONTAL DOT PLOT
# =========================================================

st.html("""
<div class="section-heading">
    07 — Silhouette Score Comparison
</div>

<div class="section-caption">
    Visual comparison of cluster separation across algorithms
</div>
""")

comparison_plot = comparison.sort_values(
    "Silhouette Score",
    ascending=True
).copy()

fig_silhouette = go.Figure()

for _, row in comparison_plot.iterrows():

    algorithm = str(row["Algorithm"])
    score = float(row["Silhouette Score"])

    point_color = (
        GOLD if score == best_silhouette
        else LAVENDER
    )

    fig_silhouette.add_trace(go.Scatter(
        x=[score],
        y=[algorithm],

        mode="markers+text",

        marker=dict(
            size=15,
            color=point_color,
            line=dict(
                color=GOLD_LIGHT,
                width=1
            )
        ),

        text=[f"{score:.4f}"],

        textposition="middle right",

        textfont=dict(
            color=TEXT,
            size=11
        ),

        showlegend=False,

        hovertemplate=(
            f"{algorithm}<br>"
            f"Silhouette Score: {score:.4f}"
            "<extra></extra>"
        )
    ))

fig_silhouette.add_vline(
    x=0,
    line_dash="dot",
    line_color=MUTED,
    opacity=0.7
)

fig_silhouette.update_layout(
    title="Silhouette Score by Algorithm",

    xaxis_title="Silhouette Score",
    yaxis_title="",

    height=370,

    showlegend=False
)

fig_silhouette = style_chart(
    fig_silhouette,
    370
)

st.plotly_chart(
    fig_silhouette,
    width="stretch",
    config={"displayModeBar": False}
)


# =========================================================
# 18. KEY FINDINGS
# =========================================================

largest_cluster = cluster_counts.loc[
    cluster_counts["Observations"].idxmax(),
    "Cluster"
]

largest_share = cluster_counts.loc[
    cluster_counts["Observations"].idxmax(),
    "Percentage"
]

highest_radiance_cluster = profile.loc[
    profile["Mean_Log_Radiance"].idxmax(),
    "Cluster Label"
]

best_algorithm = comparison.loc[
    comparison["Silhouette Score"].idxmax(),
    "Algorithm"
]

st.html("""
<div class="section-heading">
    08 — Key Findings
</div>

<div class="section-caption">
    Main observations from the clustering analysis
</div>
""")

st.html(f"""
<div class="info-panel">

    <div class="info-heading">
        CLUSTERING INSIGHTS
    </div>

    <div class="info-text">

        <b style="color:{GOLD};">
            Cluster Distribution
        </b><br>

        {escape(str(largest_cluster))} represents the largest
        group, accounting for {largest_share:.2f}% of the
        observations.

        <br><br>

        <b style="color:{LAVENDER};">
            Radiance Characteristics
        </b><br>

        {escape(str(highest_radiance_cluster))} has the highest
        mean log-transformed radiance among the identified groups.

        <br><br>

        <b style="color:{GREEN};">
            Model Evaluation
        </b><br>

        {escape(str(best_algorithm))} has the highest Silhouette
        Score among the models shown in the comparison table.

        <br><br>

        <b style="color:{GOLD};">
            Overall Interpretation
        </b><br>

        The analysis identifies groups of observations with
        different geographical and nighttime radiance
        characteristics. These patterns provide a useful
        overview of the spatial structure of global
        nighttime lights.

    </div>

</div>
""")


# =========================================================
# 19. METHODOLOGICAL NOTE
# =========================================================

st.html("""
<div class="info-panel">

    <div class="info-heading">
        METHODOLOGICAL NOTE
    </div>

    <div class="info-text">
        The K-Means results are based on 100,000 observations.
        DBSCAN and Agglomerative Clustering were evaluated
        using a smaller sample and different evaluation
        procedures. Therefore, the model comparison should
        be interpreted as an exploratory comparison rather
        than a perfectly controlled benchmark.

        <br><br>

        The box plot uses a reproducible sample of up to
        4,000 observations per cluster for visualization.
        The full dataset remains unchanged.
    </div>

</div>
""")


# =========================================================
# 20. FOOTER
# =========================================================

st.html("""
<div class="footer">

    VIIRS NIGHTTIME LIGHTS ANALYSIS

    &nbsp; · &nbsp;

    UNSUPERVISED MACHINE LEARNING

    &nbsp; · &nbsp;

    2020

</div>
""")



