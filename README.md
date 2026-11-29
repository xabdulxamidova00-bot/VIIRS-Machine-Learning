# VIIRS Nighttime Lights: Global Spatial Analysis Using Machine Learning

## Project Overview

This project investigates the global spatial distribution of nighttime light radiance and explores its relationship with human activity and urban development using satellite observations from the Visible Infrared Imaging Radiometer Suite (VIIRS).

Using annual VIIRS nighttime light data for 2020, the project applies exploratory data analysis (EDA), data preprocessing, feature engineering, and unsupervised machine learning to identify geographical patterns and distinguish areas with different levels of nighttime radiance.

An interactive multi-page Streamlit application is developed to explore the dataset, visualise geographical patterns, and present the clustering results.

## Research Objectives

- Examine the global distribution of nighttime light radiance.
- Explore spatial patterns that may be associated with human activity and urban development.
- Assess the quality and characteristics of satellite-derived data.
- Apply data preprocessing and feature engineering techniques.
- Implement and compare multiple unsupervised machine learning algorithms.
- Evaluate clustering performance using appropriate internal validation metrics.
- Present analytical findings through an interactive dashboard.

## Dataset

The study uses the VIIRS Day/Night Band (DNB) annual nighttime lights dataset for 2020, available through Google Earth Engine.

**Data source:** NOAA VIIRS Annual Nighttime Lights — Google Earth Engine.

- Dataset ID: `NOAA/VIIRS/DNB/ANNUAL_V21/20200101`
- Selected band: `average`
- Sample size: 100,000 observations
- Original variables: longitude, latitude, and average radiance

The dataset was sampled from a global geographical region using Google Earth Engine. The resulting sample is used for exploratory analysis and machine learning experiments.

## Methodology

The project follows these main stages:

1. Data Collection
2. Data Exploration
3. Data Quality Assessment
4. Data Cleaning and Transformation
5. Feature Engineering
6. Feature Scaling
7. Machine Learning and Clustering
8. Model Evaluation and Comparison
9. Interactive Visualisation

## Machine Learning Algorithms

Three unsupervised machine learning algorithms are investigated:

- **K-Means Clustering** — partitions observations into a predefined number of clusters based on their feature-space distances.
- **DBSCAN** — identifies density-based clusters and can classify observations as noise.
- **Agglomerative Clustering** — uses a hierarchical approach to group observations based on their similarity.

The models are evaluated using internal clustering validation metrics:

- Silhouette Score
- Davies–Bouldin Index
- Calinski–Harabasz Index

These metrics are used to examine cluster separation and compactness. Their interpretation considers the characteristics and limitations of each algorithm and the evaluation procedure.

## Interactive Dashboard

The multi-page Streamlit application provides the following analytical sections:

- **Data Preparation** — presents data preprocessing and transformation.
- **Data Exploration** — provides statistical summaries and geographical visualisations.
- **Clustering Analysis** — presents clustering results and model comparisons.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Streamlit
- Google Earth Engine
- Jupyter Notebook

## Project Structure

```text
VIIRS-Machine-Learning/
│
├── app/
│   ├── app.py
│   ├── pages/
│   │   ├── 0_Data_Preparation.py
│   │   ├── 1_Data_Exploration.py
│   │   └── 2_Clustering.py
│   └── assets/
│       └── earth_night.png
│
├── data_/
│   ├── VIIRS_2020_Global_Sample_new.csv
│   ├── VIIRS_KMeans_Results.csv
│   └── VIIRS_Model_Comparison.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── 02_clustering.ipynb
│
├── reports/
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Reproducibility and Installation

### Requirements

- Python 3.11 or a compatible Python version
- pip
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/xabdulxamidova00-bot/VIIRS-Machine-Learning.git
cd VIIRS-Machine-Learning
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Running the Streamlit Application

From the project root directory, run:

```bash
streamlit run app/app.py
```

The application will open in a local browser.

### Running the Jupyter Notebooks

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open the notebooks in the `notebooks/` directory.

The sample dataset and model output files should remain in the `data_/` directory so that the project can access them using the expected file paths.

## Limitations

This study uses a sample of 100,000 observations rather than the complete global VIIRS dataset. Therefore, the findings represent patterns within the selected sample and should not automatically be interpreted as a complete representation of global nighttime activity.

Nighttime radiance is used as an indirect proxy for human activity and urban development. However, light intensity does not directly measure population, economic output, or the full range of human activities. Some areas may have low radiance despite human presence, while other sources of artificial lighting may influence observed values.

The analysis is also limited by the assumptions of the selected clustering algorithms, the chosen features, and their hyperparameters. Since the study uses unsupervised learning without ground-truth cluster labels, internal validation metrics cannot independently establish the real-world correctness of the identified clusters.

## Licence

This project is distributed under the MIT License. See the `LICENSE` file for details.
