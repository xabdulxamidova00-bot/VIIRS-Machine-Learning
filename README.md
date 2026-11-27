# VIIRS Nighttime Lights: Global Spatial Analysis Using Machine Learning

## Project Overview

This project investigates the spatial distribution of human activity and urban development through global nighttime light observations from the Visible Infrared Imaging Radiometer Suite (VIIRS).

Using 2020 VIIRS nighttime light data, the project applies exploratory data analysis, data preprocessing, feature engineering, and unsupervised machine learning to identify spatial patterns and distinguish areas with different levels of nighttime radiance.

An interactive Streamlit dashboard is developed to present the dataset, visualise geographical patterns, and explore clustering results.

## Research Objectives

- Explore the global distribution of nighttime light radiance.
- Examine spatial patterns associated with human activity and urban development.
- Prepare and transform satellite-derived data for machine learning.
- Apply and compare multiple clustering algorithms.
- Present analytical findings through an interactive dashboard.

## Dataset

The study uses the VIIRS Day/Night Band annual nighttime lights dataset for 2020.

**Data source:** NOAA VIIRS Annual Nighttime Lights — Google Earth Engine.

- Dataset ID: `NOAA/VIIRS/DNB/ANNUAL_V21/20200101`
- Selected band: `average`
- Sample size: 100,000 observations
- Original variables: longitude, latitude, average radiance

## Methodology

The project follows these main stages:

1. Data Collection
2. Data Exploration
3. Data Quality Assessment
4. Data Transformation and Feature Engineering
5. Feature Scaling
6. Machine Learning and Clustering
7. Model Evaluation and Comparison
8. Interactive Visualisation

## Machine Learning Algorithms

The project explores three unsupervised learning algorithms:

- K-Means Clustering
- DBSCAN
- Agglomerative Clustering

The models are evaluated using clustering performance metrics, including Silhouette Score, Davies–Bouldin Index, and Calinski–Harabasz Index, where applicable.

## Interactive Dashboard

The Streamlit application provides several analytical sections:

- Data Preparation
- Data Exploration
- Clustering Analysis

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
├── app/
│   ├── app.py
│   ├── pages/
│   └── assets/
├── data_/
├── notebooks/
├── reports/
├── README.md
├── requirements.txt
└── LICENSE
```

## Reproducibility

The project uses Python-based data processing and machine learning workflows. Installation instructions and execution steps will be provided in this repository.

 Limitations

The analysis uses a sample of 100,000 observations rather than the complete global VIIRS dataset. Nighttime radiance is used as a proxy for
