
import html
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.preprocessing import StandardScaler


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="VIIRS | Data Preparation",
    page_icon="🌍",
    layout="wide",
)


# =========================================================
# 2. PROJECT PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data_" / "VIIRS_2020_Global_Sample_new.csv"


# =========================================================
# 3. DESIGN SYSTEM
# =========================================================

BG = "#0B1018"
SIDEBAR = "#0F1722"
CARD = "#131C29"
SURFACE = "#202C3A"
BORDER = "#293747"

GOLD = "#D6B779"
GOLD_LIGHT = "#E9D5A5"
LAVENDER = "#9583B8"
GREEN = "#789B91"

TEXT = "#DCE4ED"
MUTED = "#8997A8"


# =========================================================
# 4. GLOBAL CSS
# =========================================================

st.html("""
<style>

/* ------------------------------
   MAIN APPLICATION
------------------------------ */

.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #0B1018 !important;
    color: #DCE4ED !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ------------------------------
   SIDEBAR
------------------------------ */

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div,
[data-testid="stSidebarContent"] {
    background-color: #0F1722 !important;
}

section[data-testid="stSidebar"] {
    border-right: 1px solid #293747 !important;
}

section[data-testid="stSidebar"] * {
    color: #DCE4ED;
}

/* Sidebar navigation links */

section[data-testid="stSidebar"] a {
    color: #C3CEDB !important;
}

section[data-testid="stSidebar"] a:hover {
    color: #E9D5A5 !important;
}

/* Selected page */

section[data-testid="stSidebar"] [aria-current="page"] {
    background-color: #202C3A !important;
    border-radius: 8px;
}

/* ------------------------------
   TOP HEADER
------------------------------ */

header[data-testid="stHeader"],
.stAppHeader,
[data-testid="stToolbar"] {
    background-color: #0B1018 !important;
}

header[data-testid="stHeader"] {
    border-bottom: 1px solid #293747;
}

/* ------------------------------
   HERO
------------------------------ */

.hero {
    background: linear-gradient(
        120deg,
        #172333 0%,
        #202C3A 58%,
        #302B3D 100%
    );

    border: 1px solid #354253;
    border-radius: 20px;
    padding: 35px;
    margin-bottom: 30px;
}

.hero-label {
    color: #D6B779;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2.5px;
    margin-bottom: 13px;
}

.hero-title {
    color: #F1F3F6;
    font-size: 35px;
    font-weight: 700;
    line-height: 1.25;
    margin-bottom: 13px;
}

.hero-description {
    color: #B1BDCC;
    font-size: 14px;
    line-height: 1.85;
    max-width: 950px;
}

/* ------------------------------
   SECTION HEADINGS
------------------------------ */

.section-heading {
    color: #E9D5A5;
    font-size: 21px;
    font-weight: 650;
    margin-top: 34px;
    margin-bottom: 7px;
}

.section-caption {
    color: #8997A8;
    font-size: 12px;
    line-height: 1.7;
    margin-bottom: 18px;
}

/* ------------------------------
   INFORMATION CARDS
------------------------------ */

.info-panel {
    background-color: #131C29;
    border: 1px solid #293747;
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 15px;
    height: 100%;
}

.info-heading {
    color: #D6B779;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1.4px;
    margin-bottom: 12px;
}

.info-text {
    color: #C3CEDB;
    font-size: 13px;
    line-height: 1.9;
}

/* ------------------------------
   METRIC CARDS
------------------------------ */

.metric-card {
    background-color: #131C29;
    border: 1px solid #293747;
    border-radius: 14px;
    padding: 18px;
    min-height: 110px;
}

.metric-label {
    color: #8997A8;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.1px;
}

.metric-value {
    color: #E9D5A5;
    font-size: 26px;
    font-weight: 700;
    margin-top: 8px;
}

.metric-note {
    color: #8997A8;
    font-size: 10px;
    margin-top: 5px;
}

/* ------------------------------
   DARK CODE BLOCK
------------------------------ */

div[data-testid="stCode"],
div[data-testid="stCodeBlock"],
.stCodeBlock {
    background-color: #131C29 !important;
    border: 1px solid #354253 !important;
    border-radius: 13px !important;
    overflow: hidden !important;
}

div[data-testid="stCode"] pre,
div[data-testid="stCodeBlock"] pre,
.stCodeBlock pre,
.stCodeBlock code {
    background-color: #131C29 !important;
    color: #DCE4ED !important;
}

div[data-testid="stCode"] > div,
div[data-testid="stCodeBlock"] > div,
.stCodeBlock > div {
    background-color: #131C29 !important;
}

div[data-testid="stCode"] button,
div[data-testid="stCodeBlock"] button,
.stCodeBlock button {
    background-color: #202C3A !important;
    color: #DCE4ED !important;
    border: 1px solid #354253 !important;
    border-radius: 8px !important;
}

/* ------------------------------
   TABLES
------------------------------ */

.table-wrap {
    width: 100%;
    overflow-x: auto;
    border: 1px solid #293747;
    border-radius: 12px;
    margin: 9px 0 19px 0;
}

.custom-table {
    width: 100%;
    border-collapse: collapse;
    background-color: #131C29;
    color: #DCE4ED;
    font-size: 12px;
}

.custom-table th {
    background-color: #202C3A;
    color: #E9D5A5;
    text-align: left;
    padding: 12px 14px;
    font-weight: 700;
    border-bottom: 1px solid #354253;
    white-space: nowrap;
}

.custom-table td {
    padding: 11px 14px;
    border-bottom: 1px solid #293747;
    color: #C3CEDB;
}

.custom-table tr:nth-child(even) td {
    background-color: #162130;
}

.custom-table tr:last-child td {
    border-bottom: none;
}

/* ------------------------------
   LINKS
------------------------------ */

a {
    color: #D6B779 !important;
}

a:hover {
    color: #E9D5A5 !important;
}

/* ------------------------------
   CAPTIONS AND NOTES
------------------------------ */

.small-note {
    color: #8997A8;
    font-size: 11px;
    line-height: 1.8;
}

[data-testid="stCaptionContainer"] {
    color: #8997A8 !important;
}

/* ------------------------------
   LATEX
------------------------------ */

[data-testid="stLatex"] {
    color: #E9D5A5 !important;
}

/* ------------------------------
   FOOTER
------------------------------ */

.footer {
    border-top: 1px solid #293747;
    margin-top: 40px;
    padding-top: 18px;
    color: #8997A8;
    font-size: 10px;
    text-align: center;
}

</style>
""")


# =========================================================
# 5. HELPER FUNCTIONS
# =========================================================

def render_table(dataframe, formats=None):

    formats = formats or {}

    headers = "".join(
        f"<th>{html.escape(str(col))}</th>"
        for col in dataframe.columns
    )

    rows = []

    for _, row in dataframe.iterrows():

        cells = []

        for col in dataframe.columns:

            value = row[col]

            if pd.isna(value):
                display_value = "—"

            elif col in formats:
                display_value = formats[col].format(value)

            else:
                display_value = str(value)

            cells.append(
                f"<td>{html.escape(display_value)}</td>"
            )

        rows.append(
            "<tr>" + "".join(cells) + "</tr>"
        )

    table_html = f"""
    <div class="table-wrap">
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


def section_heading(title, caption):

    st.html(f"""
    <div class="section-heading">
        {html.escape(title)}
    </div>
    <div class="section-caption">
        {html.escape(caption)}
    </div>
    """)


def metric_card(label, value, note):

    st.html(f"""
    <div class="metric-card">

        <div class="metric-label">
            {html.escape(str(label))}
        </div>

        <div class="metric-value">
            {html.escape(str(value))}
        </div>

        <div class="metric-note">
            {html.escape(str(note))}
        </div>

    </div>
    """)


def style_chart(fig, height=350):

    fig.update_layout(
        height=height,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            color=TEXT,
            family="Arial"
        ),
        margin=dict(
            l=25,
            r=20,
            t=58,
            b=45
        ),
        title=dict(
            font=dict(
                size=15,
                color=GOLD_LIGHT
            )
        ),
        xaxis=dict(
            gridcolor=BORDER,
            zeroline=False
        ),
        yaxis=dict(
            gridcolor=BORDER,
            zeroline=False
        ),
        hoverlabel=dict(
            bgcolor=SURFACE,
            bordercolor=BORDER,
            font_color=TEXT
        )
    )

    return fig


# =========================================================
# 6. LOAD DATA
# =========================================================

@st.cache_data
def load_data(file_path):

    return pd.read_csv(
        file_path,
        sep=";"
    )


if not DATA_PATH.exists():

    st.error(
        "Dataset not found. Expected location: "
        "data_/VIIRS_2020_Global_Sample_new.csv"
    )

    st.stop()


try:

    raw_df = load_data(str(DATA_PATH))

except Exception as error:

    st.error(f"Could not read the dataset: {error}")

    st.stop()


required_columns = [
    "longitude",
    "latitude",
    "average"
]


missing_columns = [
    col for col in required_columns
    if col not in raw_df.columns
]


if missing_columns:

    st.error(
        "Missing required columns: "
        + ", ".join(missing_columns)
    )

    st.stop()


df = raw_df[required_columns].copy()


# Convert source columns to numeric values.

for col in required_columns:

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )


df = df.replace(
    [np.inf, -np.inf],
    np.nan
)


# Data quality checks before cleaning.

missing_before = int(
    df[required_columns].isna().sum().sum()
)

duplicates_before = int(
    df.duplicated(
        subset=required_columns
    ).sum()
)

rows_before_cleaning = len(df)


# Remove rows with missing required values.

df = df.dropna(
    subset=required_columns
).copy()


rows_after_cleaning = len(df)

rows_removed = (
    rows_before_cleaning - rows_after_cleaning
)


if df.empty:

    st.error(
        "No valid observations remain after cleaning."
    )

    st.stop()


# Count negative radiance values.

negative_count = int(
    (df["average"] < 0).sum()
)


# =========================================================
# 7. DATA TRANSFORMATION
# =========================================================

# Preserve original average values.

df["negative_radiance_flag"] = (
    df["average"] < 0
).astype(int)


# Create a separate non-negative variable.

df["average_nonnegative"] = (
    df["average"].clip(lower=0)
)


# Logarithmic transformation.

df["log_radiance"] = np.log1p(
    df["average_nonnegative"]
)


# =========================================================
# 8. FEATURE ENGINEERING
# =========================================================

longitude_rad = np.radians(
    df["longitude"]
)

latitude_rad = np.radians(
    df["latitude"]
)


df["geo_x"] = (
    np.cos(latitude_rad)
    * np.cos(longitude_rad)
)

df["geo_y"] = (
    np.cos(latitude_rad)
    * np.sin(longitude_rad)
)

df["geo_z"] = np.sin(
    latitude_rad
)


feature_columns = [
    "geo_x",
    "geo_y",
    "geo_z",
    "log_radiance"
]


# =========================================================
# 9. FEATURE SCALING
# =========================================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(
    df[feature_columns]
)


scaled_summary = pd.DataFrame({

    "Feature": feature_columns,

    "Scaled Mean": np.mean(
        X_scaled,
        axis=0
    ),

    "Scaled Standard Deviation": np.std(
        X_scaled,
        axis=0,
        ddof=0
    )

})


# =========================================================
# 10. HERO SECTION
# =========================================================

st.html("""
<div class="hero">

    <div class="hero-label">
        VIIRS NIGHTTIME LIGHTS | 2020
    </div>

    <div class="hero-title">
        Data Collection & Preparation
    </div>

    <div class="hero-description">

        This section documents how the VIIRS satellite
        observations were obtained, inspected and transformed
        before exploratory analysis and unsupervised
        machine learning.

        It presents the research workflow from the original
        data source to the final model input features.

    </div>

</div>
""")


# =========================================================
# 11. DATA COLLECTION
# =========================================================

section_heading(
    "01 | Data Collection",
    "The satellite data source, collection platform and sampling procedure."
)


source_col, details_col = st.columns(
    [1.15, 0.85],
    gap="large"
)


with source_col:

    st.html("""
    <div class="info-panel">

        <div class="info-heading">
            DATA SOURCE
        </div>

        <div class="info-text">

            <b style="color:#E9D5A5;">
                NOAA VIIRS Nighttime Lights
            </b>

            <br><br>

            The study uses annual nighttime-light observations
            from the Visible Infrared Imaging Radiometer Suite
            (VIIRS).

            The 2020 annual image was accessed through
            Google Earth Engine.

            <br><br>

            <b style="color:#D6B779;">Dataset ID:</b>

            NOAA/VIIRS/DNB/ANNUAL_V21/20200101

            <br>

            <b style="color:#D6B779;">Selected band:</b>

            average

            <br>

            <b style="color:#D6B779;">Platform:</b>

            Google Earth Engine

        </div>

    </div>
    """)


with details_col:

    st.html("""
    <div class="info-panel">

        <div class="info-heading">
            DATASET CHARACTERISTICS
        </div>

        <div class="info-text">

            <b style="color:#D6B779;">Year:</b>

            2020

            <br><br>

            <b style="color:#D6B779;">
                Approximate pixel size:
            </b>

            463.83 metres

            <br><br>

            <b style="color:#D6B779;">
                Radiance unit:
            </b>

            nanoWatts / sr / cm²

            <br><br>

            <b style="color:#D6B779;">
                Requested sample:
            </b>

            100,000 observations

        </div>

    </div>
    """)


st.html("""
<a href="https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_ANNUAL_V21"
   target="_blank"
   style="
       color: #D6B779;
       text-decoration: none;
       font-weight: 600;
       font-size: 14px;
       border-bottom: 1px solid #8F7950;
       padding-bottom: 3px;
   ">
   Official Google Earth Engine Dataset Documentation ↗
</a>
""")


st.markdown("**Core sampling logic used in Google Earth Engine**")

sampling_code = """# Load the 2020 VIIRS annual nighttime-light image
image = ee.Image(
    "NOAA/VIIRS/DNB/ANNUAL_V21/20200101"
).select("average")

# Define the geographical sampling region
region = ee.Geometry.Rectangle(
    [-180, -65, 180, 75]
)

# Sample 100,000 pixels from the image
sample = image.sample(
    region=region,
    numPixels=100000,
    seed=42,
    geometries=True
)"""

st.html(f"""
<div style="
    background-color: #131C29;
    border: 1px solid #354253;
    border-radius: 13px;
    padding: 22px 25px;
    margin: 12px 0 8px 0;
    overflow-x: auto;
">
    <pre style="
        background: transparent;
        color: #DCE4ED;
        font-family: Consolas, 'Courier New', monospace;
        font-size: 13px;
        line-height: 1.8;
        white-space: pre;
        margin: 0;
    "><code>{html.escape(sampling_code)}</code></pre>
</div>
""")

st.caption(
    "The code selects the 2020 VIIRS average radiance band "
    "and extracts a reproducible sample of 100,000 pixels "
    "with their geographic coordinates. The resulting "
    "sample was subsequently exported and saved as a CSV file."
)


# =========================================================
# 12. DATASET DESCRIPTION
# =========================================================

section_heading(
    "02 | Dataset Description",
    "The structure of the original CSV file before feature engineering."
)


metric_columns = st.columns(4)


metrics = [

    (
        "OBSERVATIONS",
        f"{len(df):,}",
        "Valid rows after cleaning"
    ),

    (
        "SOURCE VARIABLES",
        "3",
        "Longitude, latitude and average"
    ),

    (
        "MISSING VALUES",
        f"{missing_before:,}",
        "Detected before cleaning"
    ),

    (
        "DUPLICATE ROWS",
        f"{duplicates_before:,}",
        "Detected before cleaning"
    )

]


for column, metric in zip(
    metric_columns,
    metrics
):

    with column:

        metric_card(*metric)


st.markdown("**Original dataset preview**")


render_table(
    df[required_columns].head(8)
)


variable_table = pd.DataFrame({

    "Variable": [
        "longitude",
        "latitude",
        "average"
    ],

    "Description": [
        "Geographic longitude of the sampled pixel",
        "Geographic latitude of the sampled pixel",
        "Annual average nighttime radiance"
    ],

    "Role in the analysis": [
        "Geographic location",
        "Geographic location",
        "Nighttime-light intensity"
    ]

})


render_table(variable_table)


# =========================================================
# 13. DATA QUALITY ASSESSMENT
# =========================================================

section_heading(
    "03 | Data Quality Assessment",
    "Checks performed to assess completeness, duplication and unusual radiance values."
)


quality_left, quality_right = st.columns(
    [1.05, 0.95],
    gap="large"
)


with quality_left:

    quality_fig = go.Figure(

        go.Bar(

            x=[
                "Missing values",
                "Duplicate rows",
                "Negative radiance"
            ],

            y=[
                missing_before,
                duplicates_before,
                negative_count
            ],

            marker_color=[
                LAVENDER,
                GREEN,
                GOLD
            ],

            text=[
                str(missing_before),
                str(duplicates_before),
                str(negative_count)
            ],

            textposition="outside",

            cliponaxis=False

        )

    )

    quality_fig.update_layout(
        title="Data Quality Checks",
        yaxis_title="Count",
        showlegend=False
    )

    style_chart(
        quality_fig,
        350
    )

    st.plotly_chart(
        quality_fig,
        width="stretch"
    )


with quality_right:

    st.html(f"""
    <div class="info-panel">

        <div class="info-heading">
            QUALITY ASSESSMENT
        </div>

        <div class="info-text">

            <b style="color:#789B91;">
                Missing values:
            </b>

            {missing_before:,} missing cells were detected
            in the three required source columns.

            <br><br>

            <b style="color:#789B91;">
                Duplicate rows:
            </b>

            {duplicates_before:,} duplicate observations
            were detected.

            <br><br>

            <b style="color:#D6B779;">
                Negative radiance:
            </b>

            {negative_count:,} observations had values below zero.

            <br><br>

            Rows with missing required values were excluded.
            Negative radiance values were flagged and retained
            in the original average variable. They were clipped
            only in a separate derived variable for the
            logarithmic transformation.

        </div>

    </div>
    """)


cleaning_summary = pd.DataFrame({

    "Cleaning indicator": [
        "Rows before cleaning",
        "Rows removed due to missing required values",
        "Rows after cleaning"
    ],

    "Count": [
        rows_before_cleaning,
        rows_removed,
        rows_after_cleaning
    ]

})


render_table(cleaning_summary)


# =========================================================
# 14. DATA TRANSFORMATION
# =========================================================

section_heading(
    "04 | Data Transformation",
    "Creating a non-negative radiance variable and reducing the right-skew of the distribution."
)


transformation_left, transformation_right = st.columns(
    2,
    gap="large"
)


with transformation_left:

    st.html("""
    <div class="info-panel">

        <div class="info-heading">
            HANDLING NEGATIVE VALUES
        </div>

        <div class="info-text">

            The binary variable

            <b style="color:#E9D5A5;">
                negative_radiance_flag
            </b>

            identifies observations where original radiance
            is below zero.

            <br><br>

            A separate variable,

            <b style="color:#E9D5A5;">
                average_nonnegative
            </b>,

            is created by clipping negative values to zero.

            The original average variable remains unchanged.

        </div>

    </div>
    """)


with transformation_right:

    st.html("""
    <div class="info-panel">

        <div class="info-heading">
            LOGARITHMIC TRANSFORMATION
        </div>

        <div class="info-text">

            The radiance distribution is strongly right-skewed,
            with a small number of observations having much
            higher values.

            <br><br>

            The transformation

            <b style="color:#E9D5A5;">
                log1p(x) = log(1 + x)
            </b>

            compresses the upper tail and makes radiance
            more manageable as a clustering feature.

        </div>

    </div>
    """)


raw_99 = float(
    df["average"].quantile(0.99)
)


raw_plot_values = df["average"].clip(
    upper=raw_99
)


hist_left, hist_right = st.columns(
    2,
    gap="large"
)


with hist_left:

    raw_fig = px.histogram(
        x=raw_plot_values,
        nbins=55,
        title="Original Radiance Distribution",
        labels={
            "x": "Average radiance (upper tail clipped for display)"
        }
    )

    raw_fig.update_traces(
        marker_color=LAVENDER
    )

    style_chart(
        raw_fig,
        355
    )

    st.plotly_chart(
        raw_fig,
        width="stretch"
    )


with hist_right:

    log_fig = px.histogram(
        df,
        x="log_radiance",
        nbins=55,
        title="Log-Transformed Radiance Distribution",
        labels={
            "log_radiance": "log(1 + non-negative radiance)"
        }
    )

    log_fig.update_traces(
        marker_color=GOLD
    )

    style_chart(
        log_fig,
        355
    )

    st.plotly_chart(
        log_fig,
        width="stretch"
    )


st.html("""
<div class="small-note">

    Visualisation note: the original-radiance histogram is clipped
    at the 99th percentile only to make the main distribution easier
    to see.

    This display-only clipping does not remove or alter observations
    used in the analysis.

</div>
""")


# =========================================================
# 15. FEATURE ENGINEERING
# =========================================================

section_heading(
    "05 | Feature Engineering",
    "Converting geographic coordinates and radiance into the four model input features."
)


st.html("""
<div class="info-panel">

    <div class="info-heading">
        GEOGRAPHIC COORDINATE TRANSFORMATION
    </div>

    <div class="info-text">

        Longitude and latitude were converted into
        three-dimensional Cartesian coordinates (X, Y and Z).

        This represents geographic locations on a unit sphere
        and avoids treating longitude as a simple straight-line
        coordinate near the antimeridian.

    </div>

</div>
""")


formula_col1, formula_col2, formula_col3 = st.columns(3)


with formula_col1:

    st.latex(
        r"X = \cos(\phi)\cos(\lambda)"
    )


with formula_col2:

    st.latex(
        r"Y = \cos(\phi)\sin(\lambda)"
    )


with formula_col3:

    st.latex(
        r"Z = \sin(\phi)"
    )


st.caption(
    "Here, φ is latitude and λ is longitude, both expressed in radians."
)


feature_table = pd.DataFrame({

    "Feature": [
        "geo_x",
        "geo_y",
        "geo_z",
        "log_radiance"
    ],

    "Description": [
        "Three-dimensional geographic X coordinate",
        "Three-dimensional geographic Y coordinate",
        "Three-dimensional geographic Z coordinate",
        "Log-transformed nighttime radiance"
    ],

    "Information represented": [
        "Spatial location",
        "Spatial location",
        "Spatial location",
        "Light intensity"
    ]

})


render_table(feature_table)


# =========================================================
# 16. FEATURE SCALING
# =========================================================

section_heading(
    "06 | Feature Scaling",
    "Standardising the four input features before clustering."
)


st.html("""
<div class="info-panel">

    <div class="info-heading">
        STANDARD SCALER
    </div>

    <div class="info-text">

        StandardScaler was fitted to geo_x, geo_y, geo_z
        and log_radiance.

        It transforms each feature by subtracting its mean
        and dividing by its standard deviation.

        This places the features on comparable scales
        before distance-based clustering.

        <br><br>

        The scaled values have a mean close to zero
        and a population standard deviation close to one.

    </div>

</div>
""")


render_table(
    scaled_summary,
    formats={
        "Scaled Mean": "{:.4f}",
        "Scaled Standard Deviation": "{:.4f}"
    }
)


# =========================================================
# 17. FINAL PREPARED DATASET
# =========================================================

section_heading(
    "07 | Final Prepared Dataset",
    "Preview of the source variables and engineered variables before model fitting."
)


prepared_columns = [

    "longitude",
    "latitude",
    "average",
    "negative_radiance_flag",
    "average_nonnegative",
    "log_radiance",
    "geo_x",
    "geo_y",
    "geo_z"

]


render_table(
    df[prepared_columns].head(8)
)


st.html(f"""
<div class="info-panel">

    <div class="info-heading">
        PREPARATION SUMMARY
    </div>

    <div class="info-text">

        <b style="color:#D6B779;">
            Valid observations:
        </b>

        {len(df):,}

        <br><br>

        <b style="color:#D6B779;">
            Original source variables:
        </b>

        3

        <br><br>

        <b style="color:#D6B779;">
            Features used for clustering:
        </b>

        4 (geo_x, geo_y, geo_z and log_radiance)

        <br><br>

        <b style="color:#D6B779;">
            Scaling method:
        </b>

        StandardScaler

        <br><br>

        The resulting scaled feature matrix is the input
        representation for the project's clustering experiments.

    </div>

</div>
""")


# =========================================================
# 18. METHODOLOGICAL NOTE
# =========================================================

section_heading(
    "Methodological Note",
    "Important details for interpreting the preparation workflow."
)


st.html("""
<div class="info-panel">

    <div class="info-text">

        This study uses a sample of 100,000 observations rather
        than the complete global VIIRS raster.

        Negative radiance values are retained in the original
        source variable and separately flagged.

        Clipping to zero is applied only to the derived
        non-negative radiance variable used for log transformation.

        The 99th-percentile clipping in the original histogram
        is for display only and does not remove observations
        from the analytical dataset.

    </div>

</div>
""")


# =========================================================
# 19. FOOTER
# =========================================================

st.html("""
<div class="footer">

    VIIRS NIGHTTIME LIGHTS ANALYSIS
    |
    DATA COLLECTION & PREPARATION
    |
    2020

</div>
""")
