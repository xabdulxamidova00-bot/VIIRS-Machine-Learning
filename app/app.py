
import streamlit as st
from pathlib import Path
import base64

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="VIIRS | Nightlight Analytics",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# DESIGN
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #10131D;
    color: #E9EAF2;
}

.block-container {
    max-width: 1350px;
    padding: 2.5rem 3rem 3rem;
}

[data-testid="stSidebar"] {
    background: #151927;
    border-right: 1px solid #292E40;
}

[data-testid="stSidebar"] * {
    color: #D9DCE8;
}

h1, h2, h3, p {
    color: #E9EAF2;
}

/* HERO */

.hero {
    min-height: 430px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 55px;
    border-radius: 22px;
    overflow: hidden;
    border: 1px solid #383650;
    background-position: center center;
    background-size: cover;
    background-repeat: no-repeat;
    margin-bottom: 35px;
    box-sizing: border-box;
}

.eyebrow {
    color: #D2C2F5;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 44px;
    font-weight: 800;
    margin: 18px 0 12px;
    letter-spacing: -1.5px;
    text-shadow: 0 2px 15px rgba(0,0,0,0.35);
}

.hero p {
    color: #E0E4EF;
    font-size: 16px;
    max-width: 590px;
    line-height: 1.8;
    text-shadow: 0 2px 10px rgba(0,0,0,0.4);
}

/* SECTION */

.section-heading {
    color: #E9EAF2;
    font-size: 21px;
    font-weight: 700;
    margin: 35px 0 18px;
}

/* METRIC CARDS */

.metric-card {
    background: #1A2030;
    border: 1px solid #30384B;
    border-radius: 16px;
    padding: 24px;
    min-height: 125px;
}

.metric-label {
    color: #9DA8BD;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.metric-value {
    color: #D2C2F5;
    font-size: 29px;
    font-weight: 800;
    margin-top: 13px;
}

/* INFORMATION CARDS */

.info-card {
    background: #1A2030;
    border: 1px solid #30384B;
    border-radius: 17px;
    padding: 26px;
    min-height: 190px;
}

.info-card h3 {
    color: #D2C2F5;
    font-size: 18px;
    margin-bottom: 14px;
}

.info-card p {
    color: #B2BACB;
    font-size: 14px;
    line-height: 1.8;
}

/* FOOTER */

.footer {
    border-top: 1px solid #30384B;
    margin-top: 55px;
    padding-top: 20px;
    text-align: center;
    color: #778198;
    font-size: 11px;
    letter-spacing: 1.5px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HERO BACKGROUND IMAGE
# =========================================================

image_path = Path(__file__).parent / "assets" / "earth_night.png"

hero_background = ""

if image_path.is_file():

    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    hero_background = f"""
        background-image:
            linear-gradient(
                90deg,
                rgba(10, 15, 30, 0.88) 0%,
                rgba(10, 15, 30, 0.58) 48%,
                rgba(10, 15, 30, 0.12) 100%
            ),
            url("data:image/png;base64,{encoded_image}");
    """

else:

    hero_background = """
        background-image: linear-gradient(
            120deg,
            #25233B,
            #1B2638
        );
    """

# =========================================================
# HERO SECTION
# =========================================================

st.markdown(
    f"""
    <div class="hero" style="{hero_background}">

        <div class="eyebrow">
            SATELLITE DATA · MACHINE LEARNING · 2020
        </div>

        <h1>VIIRS Nighttime Lights</h1>

        <p>
            Discovering global patterns of artificial light through
            satellite observations, geospatial analysis and
            unsupervised machine learning.
        </p>

    </div>
    """,
    unsafe_allow_html=True
)

if not image_path.is_file():
    st.warning(
        "Background image not found. "
        "Please check that app/assets/earth_night.png "
        "is uploaded to the GitHub repository."
    )


# =========================================================
# PROJECT DATA SUMMARY
# =========================================================

st.markdown(
    '<div class="section-heading">Dataset at a Glance</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3, gap="large")

metrics = [
    (c1, "OBSERVATIONS", "100,000"),
    (c2, "MISSING VALUES", "0"),
    (c3, "DUPLICATES", "0")
]

for col, label, value in metrics:

    with col:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# RESEARCH OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-heading">Research Overview</div>',
    unsafe_allow_html=True
)

left, right = st.columns([1.25, 1], gap="large")

with left:

    st.markdown("""
    <div class="info-card">

        <h3>🌍 Research Objective</h3>

        <p>
        This project analyses nighttime light intensity using
        satellite observations from the VIIRS 2020 dataset.
        </p>

        <p>
        Geographic coordinates and radiance values are used
        to explore spatial patterns through unsupervised
        machine learning.
        </p>

    </div>
    """, unsafe_allow_html=True)


with right:

    st.markdown("""
    <div class="info-card">

        <h3>⚙️ Machine Learning Methods</h3>

        <p>01 — K-Means Clustering</p>
        <p>02 — DBSCAN</p>
        <p>03 — Agglomerative Clustering</p>

        <p>
        Three approaches are compared to investigate
        spatial clustering patterns and evaluate
        clustering performance.
        </p>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    VIIRS NIGHTTIME LIGHTS ANALYTICS · 2020
</div>
""", unsafe_allow_html=True)


         
