
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="VIIRS | Data Exploration",
    page_icon="🌍",
    layout="wide"
)


# =========================================================
# OPTIONAL CARTOPY SUPPORT
# =========================================================

try:
    import cartopy.io.shapereader as shapereader
    CARTOPY_AVAILABLE = True
except ImportError:
    CARTOPY_AVAILABLE = False


# =========================================================
# PREMIUM DESIGN SYSTEM
# =========================================================

BG = "#0B1018"
CARD = "#131C29"
SURFACE = "#202C3A"
GOLD = "#D6B779"
GOLD_LIGHT = "#E8D5A9"
TEXT = "#DCE4ED"
MUTED = "#8997A8"
BORDER = "#293747"
OCEAN = "#0A111B"
LAND = "#192737"


# =========================================================
# GLOBAL CSS
# =========================================================

st.markdown(
    """
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap'
    );

    :root {
        --bg: #0B1018;
        --card: #131C29;
        --surface: #202C3A;
        --gold: #D6B779;
        --text: #DCE4ED;
        --muted: #8997A8;
        --border: #293747;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: var(--bg);
        color: var(--text);
    }

    .block-container {
        max-width: 1550px;
        padding: 2rem 3rem 3rem;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background: #101722;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] * {
        color: var(--text);
    }

    /* HEADINGS */

    h1, h2, h3, h4 {
        color: var(--text) !important;
        font-weight: 600 !important;
        letter-spacing: -0.5px;
    }

    p {
        color: var(--muted);
    }

    .eyebrow {
        color: var(--gold);
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 2.5px;
        margin-bottom: 12px;
    }

    .hero-title {
        color: var(--text);
        font-size: 39px;
        font-weight: 700;
        letter-spacing: -1.3px;
        margin: 0 0 10px 0;
    }

    .hero-description {
        color: var(--muted);
        font-size: 14px;
        line-height: 1.8;
        max-width: 750px;
    }

    .section-title {
        color: var(--text);
        font-size: 21px;
        font-weight: 600;
        letter-spacing: -0.5px;
        margin-top: 38px;
        margin-bottom: 7px;
    }

    .section-description {
        color: var(--muted);
        font-size: 13px;
        line-height: 1.7;
        margin-bottom: 20px;
    }

    
    
    /* KPI CARDS */

    .metric-card {
        background: linear-gradient(135deg, #192638 0%, #111B28 100%) !important;
        border: 1px solid #344457 !important;
        border-radius: 16px !important;
        padding: 22px 23px !important;
        min-height: 135px !important;
        box-sizing: border-box !important;
        position: relative !important;
        overflow: hidden !important;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.18) !important;
        transition: all 0.25s ease !important;
    }

    .metric-card:hover {
        border-color: #D6B779 !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.28) !important;
    }

    .metric-card .metric-label {
        color: #A4B0BE !important;
        font-size: 10px !important;
        font-weight: 700 !important;
        letter-spacing: 1.8px !important;
        text-transform: uppercase !important;
        margin: 0 0 16px 0 !important;
    }

    .metric-card .metric-value {
        color: #E8D5A8 !important;
        font-size: 30px !important;
        font-weight: 800 !important;
        line-height: 1.2 !important;
        letter-spacing: -0.8px !important;
        margin: 0 !important;
        font-variant-numeric: tabular-nums !important;
    }

    .metric-card .metric-note {
        color: #8997A8 !important;
        font-size: 11px !important;
        line-height: 1.5 !important;
        margin: 10px 0 0 0 !important;
    }


    /* PANELS */

    .info-panel {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 11px;
        padding: 19px 22px;
        margin-top: 17px;
        margin-bottom: 10px;
    }

    .info-heading {
        color: var(--gold);
        font-weight: 600;
        font-size: 13px;
        margin-bottom: 8px;
    }

    .info-text {
        color: #AAB6C5;
        font-size: 13px;
        line-height: 1.8;
    }

    /* INPUTS */

    .stSlider label,
    .stSelectbox label {
        color: var(--text) !important;
    }

    div[data-baseweb="select"] > div {
        background: var(--card);
        border-color: var(--border);
    }

    /* DATAFRAME */

    div[data-testid="stDataFrame"] {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 11px;
        overflow: hidden;
    }

    /* BUTTONS */

    .stButton > button {
        background: var(--surface);
        color: var(--text);
        border: 1px solid var(--border);
        border-radius: 8px;
    }

    .stButton > button:hover {
        border-color: var(--gold);
        color: var(--gold);
    }

    /* DIVIDERS */

    hr {
        border-color: var(--border);
        opacity: 0.8;
    }

    /* FOOTER */

    .footer {
        border-top: 1px solid var(--border);
        padding-top: 22px;
        margin-top: 55px;
        text-align: center;
        color: #738195;
        font-size: 10px;
        letter-spacing: 1.7px;
    }

    /* RESPONSIVE */

    @media (max-width: 768px) {
        .block-container {
            padding: 1.3rem 1rem 2rem;
        }

        .hero-title {
            font-size: 30px;
        }

        .metric-value {
            font-size: 23px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# PLOTLY THEME
# =========================================================

def apply_plot_style(fig, height=480):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            family="DM Sans",
            color=TEXT,
            size=12
        ),
        margin=dict(
            l=45,
            r=35,
            t=45,
            b=45
        ),
        hoverlabel=dict(
            bgcolor=SURFACE,
            bordercolor=GOLD,
            font=dict(
                family="DM Sans",
                color=TEXT
            )
        )
    )

    return fig


# =========================================================
# LOAD AND VALIDATE DATA
# =========================================================

@st.cache_data
def load_data():

    path = (
        Path(__file__).resolve().parents[2]
        / "data_"
        / "VIIRS_2020_Global_Sample_new.csv"
    )

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    frame = pd.read_csv(path, sep=";")

    frame.columns = frame.columns.str.strip()

    required_columns = [
        "longitude",
        "latitude",
        "average"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in frame.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    for column in required_columns:
        frame[column] = pd.to_numeric(
            frame[column],
            errors="coerce"
        )

    frame = frame.replace(
        [np.inf, -np.inf],
        np.nan
    )

    return frame


try:
    df = load_data()

except Exception as error:
    st.error(
        f"Unable to load the VIIRS dataset: {error}"
    )
    st.stop()


# Keep valid geographical coordinates for filtering.

coordinate_data = df.dropna(
    subset=["longitude", "latitude"]
)

if coordinate_data.empty:
    st.error(
        "The dataset does not contain valid geographical coordinates."
    )
    st.stop()


# =====================================================
# PAGE HEADER
# =====================================================

st.markdown(
    """
    <div class="eyebrow">
        VIIRS NIGHTTIME LIGHTS · ANALYTICS
    </div>

    <div class="hero-title">
        Data Exploration
    </div>

    <div class="hero-description">
        Exploring geographical patterns and nighttime
        radiance using sampled global VIIRS satellite
        observations from 2020.
    </div>

    <div class="hero-divider"></div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("## Exploration Controls")

st.sidebar.caption(
    "Customize the geographical selection"
)

st.sidebar.markdown("---")

lon_min = float(
    coordinate_data["longitude"].min()
)

lon_max = float(
    coordinate_data["longitude"].max()
)

lat_min = float(
    coordinate_data["latitude"].min()
)

lat_max = float(
    coordinate_data["latitude"].max()
)

lon_range = st.sidebar.slider(
    "Longitude range",
    min_value=lon_min,
    max_value=lon_max,
    value=(lon_min, lon_max),
    format="%.1f°",
    key="longitude_filter"
)

lat_range = st.sidebar.slider(
    "Latitude range",
    min_value=lat_min,
    max_value=lat_max,
    value=(lat_min, lat_max),
    format="%.1f°",
    key="latitude_filter"
)

data = df[
    df["longitude"].between(*lon_range)
    & df["latitude"].between(*lat_range)
].copy()

st.sidebar.markdown("---")

st.sidebar.markdown("**Dataset information**")

st.sidebar.caption("Satellite: VIIRS DNB")
st.sidebar.caption("Year: 2020")
st.sidebar.caption(f"Original sample: {len(df):,} records")
st.sidebar.caption(f"Selected: {len(data):,} records")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Use the geographical filters to explore different regions."
)



# =========================================================
# DATASET OVERVIEW
# =========================================================

st.markdown(
    """
    <div class="section-title">
        Dataset Overview
    </div>
    <div class="section-description">
        Key information about the currently selected observations.
    </div>
    """,
    unsafe_allow_html=True
)

kpi_columns = st.columns(4, gap="medium")

kpi_items = [
    (
        "OBSERVATIONS",
        f"{len(data):,}",
        "Selected records"
    ),
    (
        "DATA FEATURES",
        f"{len(df.columns)}",
        "Available variables"
    ),
    (
        "MISSING VALUES",
        f"{data.isna().sum().sum():,}",
        "Incomplete cells"
    ),
    (
        "DUPLICATES",
        f"{data.duplicated().sum():,}",
        "Repeated records"
    )
]

for column, (label, value, note) in zip(
    kpi_columns,
    kpi_items
):
    with column:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# EMPTY SELECTION CHECK
# =========================================================

if data.empty:

    st.warning(
        "No observations match the selected geographical ranges. "
        "Please adjust the sidebar filters."
    )

    st.stop()


# =========================================================
# STATISTICAL PROFILE
# =========================================================

st.markdown(
    """
    <div class="section-title">
        Statistical Profile
    </div>

    <div class="section-description">
        Descriptive statistics of longitude, latitude and
        nighttime radiance for the selected observations.
    </div>
    """,
    unsafe_allow_html=True
)

stats = data[
    ["longitude", "latitude", "average"]
].describe().T.reset_index()

stats.columns = [
    "Variable",
    "Count",
    "Mean",
    "Std",
    "Minimum",
    "25%",
    "Median",
    "75%",
    "Maximum"
]

stats["Variable"] = stats["Variable"].map({
    "longitude": "Longitude",
    "latitude": "Latitude",
    "average": "Nighttime Radiance"
})


stats_style = (
    stats.style
    .format({
        "count": "{:,.0f}",
        "mean": "{:.4f}",
        "std": "{:.4f}",
        "min": "{:.4f}",
        "25%": "{:.4f}",
        "50%": "{:.4f}",
        "75%": "{:.4f}",
        "max": "{:.4f}",
    })
    .set_properties(**{
        "background-color": "#131C29",
        "color": "#DCE4ED",
        "border": "1px solid #293747",
        "text-align": "center",
        "padding": "12px 16px",
        "font-size": "13px",
    })
    .set_table_styles([
        {
            "selector": "th",
            "props": [
                ("background-color", "#202C3A"),
                ("color", "#D6B779"),
                ("font-weight", "600"),
                ("text-align", "center"),
                ("padding", "13px 16px"),
                ("border", "1px solid #293747"),
            ],
        },
        {
            "selector": "td",
            "props": [
                ("border", "1px solid #293747"),
            ],
        },
        {
            "selector": "table",
            "props": [
                ("border-collapse", "collapse"),
                ("width", "100%"),
            ],
        },
    ])
)


st.dataframe(
    stats_style,
    width="stretch",
    hide_index=True
)



# =========================================================
# RADIANCE DISTRIBUTION
# =========================================================

st.markdown(
    """
    <div class="section-title">
        Radiance Distribution
    </div>

    <div class="section-description">
        Distribution of nighttime light intensity across
        the selected VIIRS observations.
    </div>
    """,
    unsafe_allow_html=True
)

values = data["average"].dropna()

if not values.empty:

    # Prepare values for visualization only
    clean_values = values.clip(lower=0)
    log_values = np.log1p(clean_values)

    # Statistical measures
    median_value = float(clean_values.median())
    p95_value = float(clean_values.quantile(0.95))
    max_value = float(clean_values.max())

    median_log = float(np.log1p(median_value))
    p95_log = float(np.log1p(p95_value))

    # Histogram
    fig_hist = px.histogram(
        x=log_values,
        nbins=60,
        labels={
            "x": "Log-transformed radiance",
            "count": "Number of observations"
        }
    )

    # Dark lavender palette
    LAVENDER = "#A99AD6"
    LAVENDER_LIGHT = "#C8BCEB"
    LAVENDER_DARK = "#8172B5"

    fig_hist.update_traces(
        marker=dict(
            color=LAVENDER,
            line=dict(
                color=LAVENDER_LIGHT,
                width=0.7
            )
        ),
        opacity=0.90,
        hovertemplate=(
            "Log radiance: %{x:.3f}<br>"
            "Observations: %{y:,}"
            "<extra></extra>"
        )
    )

    # Median reference line
    fig_hist.add_vline(
        x=median_log,
        line_dash="dash",
        line_color=LAVENDER_DARK,
        line_width=2,
        annotation_text="Median",
        annotation_position="top",
        annotation_font_color=LAVENDER_LIGHT
    )

    # 95th percentile reference line
    fig_hist.add_vline(
        x=p95_log,
        line_dash="dot",
        line_color=LAVENDER_LIGHT,
        line_width=2,
        annotation_text="95th percentile",
        annotation_position="top",
        annotation_font_color=LAVENDER_LIGHT
    )

    # Apply existing dashboard style
    apply_plot_style(
        fig_hist,
        height=450
    )

    fig_hist.update_layout(
        bargap=0.07,
        showlegend=False,
        xaxis=dict(
            title="Log(1 + radiance)",
            showgrid=False,
            zeroline=False,
            linecolor=BORDER
        ),
        yaxis=dict(
            title="Number of observations",
            gridcolor=BORDER,
            zeroline=False
        ),
        margin=dict(
            l=50,
            r=30,
            t=65,
            b=60
        )
    )

    st.plotly_chart(
        fig_hist,
        width="stretch",
        config={
            "displayModeBar": False,
            "responsive": True
        },
        key="radiance_histogram"
    )

    # Distribution summary
    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric(
            "Median radiance",
            f"{median_value:.4f}"
        )

    with m2:
        st.metric(
            "95th percentile",
            f"{p95_value:.4f}"
        )

    with m3:
        st.metric(
            "Maximum radiance",
            f"{max_value:.4f}"
        )

    
    # Chart Interpretation
    interpretation_html = """
    <div style="
        background: linear-gradient(135deg, #1B1B30 0%, #151827 100%);
        border: 1px solid #393653;
        border-left: 3px solid #A99AD6;
        border-radius: 13px;
        padding: 21px 24px;
        margin-top: 18px;
        margin-bottom: 25px;
    ">
        <div style="
            color: #C8BCEB;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 2px;
            margin-bottom: 11px;
        ">
            CHART INTERPRETATION
        </div>
        <div style="
            color: #B0B1C5;
            font-size: 13px;
            line-height: 1.85;
        ">
            The histogram illustrates the distribution of
            nighttime radiance after logarithmic transformation.
            This transformation makes variations across low
            and high intensity observations easier to examine.
            The dashed dark lavender line represents the median,
            while the lighter lavender line marks the
            95th percentile.
        </div>
    </div>
    """

    st.markdown(
        interpretation_html,
        unsafe_allow_html=True
    )


    st.caption(
        "Negative radiance values are clipped to zero for this "
        "visualization only. The original dataset is unchanged."
    )

else:

    st.info(
        "No valid radiance values are available for this selection."
    )






# =========================================================
# GLOBAL GEOGRAPHIC DISTRIBUTION
# =========================================================

st.markdown(
    """
    <div class="section-title">
        Global Nighttime Light Distribution
    </div>

    <div class="section-description">
        Spatial distribution of sampled VIIRS observations.
        Brighter colours indicate higher nighttime radiance.
    </div>
    """,
    unsafe_allow_html=True
)

map_data = data[
    ["longitude", "latitude", "average"]
].dropna().copy()

map_data["Radiance"] = map_data["average"].clip(lower=0)

map_data["Log radiance"] = np.log1p(
    map_data["Radiance"]
)

if len(map_data) > 18000:
    map_data = map_data.sample(
        n=18000,
        random_state=42
    )

if not map_data.empty:

    upper_map = max(
        float(map_data["Log radiance"].quantile(0.99)),
        0.01
    )

    # Lavender for low intensity,
    # original gold for brighter lights
    GOLD_LAVENDER_SCALE = [
        [0.00, "#39314F"],
        [0.20, "#55496F"],
        [0.40, "#776447"],
        [0.60, "#B28D53"],
        [0.80, "#D6B779"],
        [1.00, "#FFF0C2"]
    ]

    fig_map = px.scatter_geo(
        map_data,
        lon="longitude",
        lat="latitude",
        color="Log radiance",
        color_continuous_scale=GOLD_LAVENDER_SCALE,
        range_color=(0, upper_map),
        projection="natural earth",
        hover_data={
            "longitude": ":.3f",
            "latitude": ":.3f",
            "Radiance": ":.4f",
            "Log radiance": False
        },
        labels={
            "longitude": "Longitude",
            "latitude": "Latitude",
            "Log radiance": "Log radiance"
        }
    )

    fig_map.update_geos(
        showland=True,
        landcolor=LAND,
        showocean=True,
        oceancolor=OCEAN,
        showcountries=True,
        countrycolor="#607185",
        countrywidth=0.7,
        showcoastlines=True,
        coastlinecolor="#A0ADBD",
        showframe=False,
        showlakes=True,
        lakecolor=OCEAN,
        bgcolor=BG
    )

    fig_map.update_traces(
        marker=dict(
            size=4,
            opacity=0.82,
            line=dict(width=0)
        )
    )

    fig_map.update_layout(
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(
            family="DM Sans",
            color=TEXT
        ),
        height=610,
        margin=dict(
            l=5,
            r=5,
            t=25,
            b=5
        ),
        coloraxis_colorbar=dict(
            title=dict(
                text="Log radiance",
                font=dict(color=TEXT)
            ),
            tickfont=dict(color=TEXT),
            thickness=15,
            outlinewidth=0
        )
    )

    st.plotly_chart(
        fig_map,
        width="stretch",
        config={
            "displayModeBar": True,
            "scrollZoom": True,
            "displaylogo": False,
            "responsive": True
        },
               key="viirs_global_map"
    )

    st.markdown(
        """
        <div style="
            background-color: #191F2E;
            border: 1px solid #8172B5;
            border-radius: 12px;
            padding: 20px;
            margin-top: 15px;
        ">
            <h4 style="color: #C8BCEB; margin: 0 0 10px 0;">
                Geographic Map Interpretation
            </h4>
            <p style="
                color: #DCE4ED;
                font-size: 14px;
                line-height: 1.8;
                margin: 0;
            ">
                Each point represents a sampled VIIRS observation.
                Dark lavender shades indicate lower nighttime
                radiance, while champagne gold and pale golden
                shades represent higher intensity. The logarithmic
                colour scale improves the visibility of differences
                between observations.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        f"Displaying {len(map_data):,} observations from "
        f"{len(data):,} selected records. "
        "The colour scale is capped at the 99th percentile "
        "for visualization."
    )

else:

    st.info(
        "No geographical observations are available."
    )


# =========================================================
# 3D EARTH GLOBE — HELPER FUNCTIONS
# =========================================================

def add_globe_line(fig, longitudes, latitudes, name, color, width):

    lon_r = np.radians(np.asarray(longitudes))
    lat_r = np.radians(np.asarray(latitudes))

    radius = 1.003

    x = radius * np.cos(lat_r) * np.cos(lon_r)
    y = radius * np.cos(lat_r) * np.sin(lon_r)
    z = radius * np.sin(lat_r)

    fig.add_trace(
        go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode="lines",
            line=dict(
                color=color,
                width=width
            ),
            hoverinfo="skip",
            showlegend=False,
            name=name
        )
    )


def add_fallback_graticule(fig):

    # Meridians

    latitude_values = np.linspace(
        -90,
        90,
        100
    )

    for longitude in range(-180, 180, 30):

        longitude_values = np.full(
            len(latitude_values),
            longitude
        )

        add_globe_line(
            fig,
            longitude_values,
            latitude_values,
            "Meridian",
            "#34465B",
            1
        )

    # Parallels

    longitude_values = np.linspace(
        -180,
        180,
        160
    )

    for latitude in range(-60, 61, 30):

        latitude_values = np.full(
            len(longitude_values),
            latitude
        )

        add_globe_line(
            fig,
            longitude_values,
            latitude_values,
            "Parallel",
            "#34465B",
            1
        )


def get_country_boundaries():

    if not CARTOPY_AVAILABLE:
        return None

    try:

        shp = shapereader.natural_earth(
            resolution="110m",
            category="cultural",
            name="admin_0_countries"
        )

        reader = shapereader.Reader(shp)

        border_x = []
        border_y = []
        border_z = []

        for geometry in reader.geometries():

            if geometry.geom_type == "Polygon":

                polygons = [geometry]

            elif geometry.geom_type == "MultiPolygon":

                polygons = list(geometry.geoms)

            else:

                continue

            for polygon in polygons:

                coords = list(
                    polygon.exterior.coords
                )

                previous_lon = None

                for lon, lat in coords:

                    # Split lines crossing the date line.

                    if (
                        previous_lon is not None
                        and abs(lon - previous_lon) > 180
                    ):

                        border_x.append(None)
                        border_y.append(None)
                        border_z.append(None)

                    lon_r = np.radians(lon)
                    lat_r = np.radians(lat)

                    radius = 1.004

                    border_x.append(
                        radius
                        * np.cos(lat_r)
                        * np.cos(lon_r)
                    )

                    border_y.append(
                        radius
                        * np.cos(lat_r)
                        * np.sin(lon_r)
                    )

                    border_z.append(
                        radius
                        * np.sin(lat_r)
                    )

                    previous_lon = lon

                border_x.append(None)
                border_y.append(None)
                border_z.append(None)

        if not border_x:
            return None

        return border_x, border_y, border_z

    except Exception:
        return None


# =========================================================
# 3D EARTH GLOBE
# =========================================================

st.markdown(
    """
    <div class="section-title">
        Earth at Night — 3D Visualization
    </div>

    <div class="section-description">
        Interactive three-dimensional visualization of
        sampled nighttime radiance observations on a
        spherical Earth model.
    </div>
    """,
    unsafe_allow_html=True
)

globe_data = data[
    ["longitude", "latitude", "average"]
].dropna().copy()

if len(globe_data) > 10000:

    globe_data = globe_data.sample(
        n=10000,
        random_state=42
    )

if not globe_data.empty:

    # -----------------------------------------------------
    # PREPARE GEOGRAPHICAL COORDINATES
    # -----------------------------------------------------

    lon_rad = np.radians(
        globe_data["longitude"].to_numpy()
    )

    lat_rad = np.radians(
        globe_data["latitude"].to_numpy()
    )

    globe_data["x"] = (
        np.cos(lat_rad) * np.cos(lon_rad)
    )

    globe_data["y"] = (
        np.cos(lat_rad) * np.sin(lon_rad)
    )

    globe_data["z"] = np.sin(lat_rad)

    globe_data["radiance"] = (
        globe_data["average"].clip(lower=0)
    )

    globe_data["log_radiance"] = np.log1p(
        globe_data["radiance"]
    )

    upper_globe = max(
        float(
            globe_data["log_radiance"].quantile(0.99)
        ),
        0.01
    )

    # -----------------------------------------------------
    # CREATE SPHERICAL EARTH SURFACE
    # -----------------------------------------------------

    u = np.linspace(
        0,
        2 * np.pi,
        160
    )

    v = np.linspace(
        -np.pi / 2,
        np.pi / 2,
        100
    )

    U, V = np.meshgrid(u, v)

    sphere_x = np.cos(V) * np.cos(U)
    sphere_y = np.cos(V) * np.sin(U)
    sphere_z = np.sin(V)

    fig_globe = go.Figure()

    fig_globe.add_trace(
        go.Surface(
            x=sphere_x,
            y=sphere_y,
            z=sphere_z,
            colorscale=[
                [0.0, "#080E18"],
                [0.35, "#142235"],
                [0.65, "#1B2B3E"],
                [1.0, "#0A111D"]
            ],
            showscale=False,
            opacity=1,
            hoverinfo="skip",
            lighting=dict(
                ambient=0.85,
                diffuse=0.45,
                roughness=0.95,
                specular=0.1
            ),
            name="Earth"
        )
    )

    # -----------------------------------------------------
    # COUNTRY BOUNDARIES OR FALLBACK GRID
    # -----------------------------------------------------

    boundaries = get_country_boundaries()

    if boundaries is not None:

        border_x, border_y, border_z = boundaries

        fig_globe.add_trace(
            go.Scatter3d(
                x=border_x,
                y=border_y,
                z=border_z,
                mode="lines",
                line=dict(
                    color="#8295A9",
                    width=1.2
                ),
                hoverinfo="skip",
                showlegend=False,
                name="Country boundaries"
            )
        )

        boundary_message = (
            "Natural Earth country boundaries"
        )

    else:

        add_fallback_graticule(fig_globe)

        boundary_message = (
            "Graticule fallback: meridians and parallels"
        )

        if not CARTOPY_AVAILABLE:

            st.info(
                "3D globe is working with a geographical grid. "
                "Install Cartopy to enable country boundaries."
            )

        else:

            st.info(
                "Country boundary data could not be loaded. "
                "The 3D globe is using its geographical grid instead."
            )

    # -----------------------------------------------------
    # VIIRS OBSERVATION POINTS
    # -----------------------------------------------------

    fig_globe.add_trace(
        go.Scatter3d(
            x=globe_data["x"] * 1.008,
            y=globe_data["y"] * 1.008,
            z=globe_data["z"] * 1.008,
            mode="markers",
            marker=dict(
                size=2.8,
                color=globe_data["log_radiance"],
                colorscale=[
                    [0.0, "#67583F"],
                    [0.30, "#A1814D"],
                    [0.60, "#D0AA69"],
                    [0.85, "#E9D09B"],
                    [1.0, "#FFF0C2"]
                ],
                cmin=0,
                cmax=upper_globe,
                opacity=0.95,
                colorbar=dict(
                    title=dict(
                        text="Log radiance",
                        font=dict(
                            color=TEXT,
                            size=12
                        )
                    ),
                    tickfont=dict(
                        color=TEXT,
                        size=10
                    ),
                    thickness=14,
                    len=0.62,
                    outlinewidth=0
                )
            ),
            customdata=np.column_stack((
                globe_data["longitude"],
                globe_data["latitude"],
                globe_data["radiance"]
            )),
            hovertemplate=(
                "<b>VIIRS Observation</b><br>"
                "Longitude: %{customdata[0]:.3f}°<br>"
                "Latitude: %{customdata[1]:.3f}°<br>"
                "Radiance: %{customdata[2]:.4f}"
                "<extra></extra>"
            ),
            name="VIIRS observations"
        )
    )

    # -----------------------------------------------------
    # HIGHLIGHT BRIGHTEST 5% OF OBSERVATIONS
    # -----------------------------------------------------

    brightness_threshold = float(
        globe_data["log_radiance"].quantile(0.95)
    )

    bright = globe_data[
        globe_data["log_radiance"]
        >= brightness_threshold
    ]

    # Outer glow

    fig_globe.add_trace(
        go.Scatter3d(
            x=bright["x"] * 1.011,
            y=bright["y"] * 1.011,
            z=bright["z"] * 1.011,
            mode="markers",
            marker=dict(
                size=9,
                color="#D6B779",
                opacity=0.13
            ),
            hoverinfo="skip",
            showlegend=False
        )
    )

    # Inner glow

    fig_globe.add_trace(
        go.Scatter3d(
            x=bright["x"] * 1.013,
            y=bright["y"] * 1.013,
            z=bright["z"] * 1.013,
            mode="markers",
            marker=dict(
                size=4,
                color="#E8C98E",
                opacity=0.38
            ),
            hoverinfo="skip",
            showlegend=False
        )
    )

    # Bright centres

    fig_globe.add_trace(
        go.Scatter3d(
            x=bright["x"] * 1.015,
            y=bright["y"] * 1.015,
            z=bright["z"] * 1.015,
            mode="markers",
            marker=dict(
                size=2.2,
                color="#FFF0C2",
                opacity=1
            ),
            hoverinfo="skip",
            showlegend=False
        )
    )

    
    # -----------------------------------------------------
    # FINAL GLOBE LAYOUT
    # -----------------------------------------------------

    fig_globe.update_layout(
        height=720,
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(
            family="DM Sans",
            color=TEXT,
            size=12
        ),
        margin=dict(
            l=0,
            r=0,
            t=5,
            b=0
        ),
        showlegend=False,
        scene=dict(
            bgcolor=BG,
            xaxis=dict(
                visible=False,
                range=[-1.25, 1.25]
            ),
            yaxis=dict(
                visible=False,
                range=[-1.25, 1.25]
            ),
            zaxis=dict(
                visible=False,
                range=[-1.25, 1.25]
            ),
            aspectmode="cube",
            dragmode="turntable",
            camera=dict(
                eye=dict(
                    x=1.7,
                    y=1.7,
                    z=1.15
                ),
                projection=dict(
                    type="orthographic"
                )
            )
        )
    )

    st.plotly_chart(
        fig_globe,
        width="stretch",
        config={
            "displayModeBar": True,
            "scrollZoom": True,
            "displaylogo": False,
            "responsive": True
        },
        key="viirs_earth_globe"
    )


    
    
    
    # -----------------------------------------------------
    # GLOBE INFORMATION PANEL
    # -----------------------------------------------------

    with st.container(border=True):

        st.markdown(
            """
            <div style="
                color: #D6B779;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 2px;
                margin-bottom: 8px;
            ">
                INTERACTIVE VISUALIZATION
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("### Exploring the 3D Globe")

        st.caption(
            "Explore the global distribution of nighttime lights "
            "using the interactive Earth visualization."
        )

        st.divider()

        col1, col2 = st.columns(2, gap="large")

        with col1:
            st.markdown("**01 · ROTATE**")
            st.caption("Click and drag to rotate the globe.")

            st.markdown("**02 · ZOOM**")
            st.caption("Use the mouse wheel to zoom in and out.")

        with col2:
            st.markdown("**03 · INSPECT**")
            st.caption("Hover over observation points to explore their values.")

            st.markdown("**04 · BRIGHTEST OBSERVATIONS**")
            st.caption(
                "The golden glow highlights the brightest "
                "5% of sampled observations."
            )

    st.caption(
        f"VIIRS 2020  |  {len(globe_data):,} displayed observations  |  "
        f"{len(bright):,} highlighted observations  |  "
        f"{boundary_message}"
    )


else:

    st.warning(
        "No valid geographical observations are available for the 3D globe."
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        VIIRS NIGHTTIME LIGHTS ANALYTICS · 2020
    </div>
    """,
    unsafe_allow_html=True
)






