# 🌍 AeroWatch

## Smart Air Quality Analytics & Forecasting for Indian Cities

AeroWatch is a Python-based air quality analytics and forecasting project designed to analyse historical AQI records across Indian cities.

### Project Objectives
- Analyse historical air quality trends.
- Compare pollution levels across cities.
- Study major air pollutants.
- Forecast future AQI values.
- Evaluate forecasting model performance.
- Present insights through an interactive dashboard.

### Technology Stack
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Scikit-learn
- ARIMA and Prophet
- Streamlit

### Dataset
Historical air quality dataset covering 2015–2020.

### Dashboard Features
1. Air Quality Overview
2. City-wise Air Quality Analysis
3. Historical AQI Trends
4. AQI Data Quality Check
5. City-wise AQI Forecast
6. City-wise Insights Report
7. Pollutant Analysis
8. Forecast Model Evaluation

### Project Structure
- `app.py` – Streamlit dashboard
- `dataset/` – Original datasets
- `City_Forecasts/` – Forecast outputs
- `Trained_Models/` – Saved forecasting models
- CSV files – Processed data and analysis results
- `requirements.txt` – Project dependencies

### How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the dashboard:

```bash
streamlit run app.py
```

### Data Limitation
The project uses historical data from 2015–2020. Forecasts are model-based estimates and should not be interpreted as real-time AQI measurements.

### Project Name
AeroWatch – Smart Air Quality Analytics & Forecasting for Indian Cities