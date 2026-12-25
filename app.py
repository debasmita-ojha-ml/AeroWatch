
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

# Configure the dashboard
st.set_page_config(
    page_title="AeroWatch | Air Quality Analytics",
    page_icon="🌍",
    layout="wide"
)

# Define the project directory
BASE_DIR = Path(__file__).resolve().parent

# Display the dashboard header
st.title("🌍 AeroWatch")
st.subheader("Smart Air Quality Analytics & Forecasting for Indian Cities")

st.markdown("""
Monitor historical air quality, explore pollution patterns,
and analyse AQI forecasts across major Indian cities.
""")

st.divider()


# Load project datasets
@st.cache_data
def load_data():

    cleaned_data = pd.read_csv(
        BASE_DIR / "AeroWatch_Cleaned_Dataset.csv"
    )

    forecast_data = pd.read_csv(
        BASE_DIR / "AeroWatch_Forecast_Comparison.csv"
    )

    city_insights = pd.read_csv(
        BASE_DIR / "AeroWatch_City_Insights.csv"
    )

    pollutant_data = pd.read_csv(
        BASE_DIR / "AeroWatch_Pollutant_Analysis.csv"
    )

    model_metrics = pd.read_csv(
        BASE_DIR / "AeroWatch_Model_Metrics.csv"
    )

    return (
        cleaned_data,
        forecast_data,
        city_insights,
        pollutant_data,
        model_metrics
    )


# Load datasets and handle missing files
try:
    (
        df,
        forecast_df,
        insights_df,
        pollutant_df,
        metrics_df
    ) = load_data()

    st.success("All AeroWatch datasets loaded successfully!")

except FileNotFoundError as error:
    st.error(f"Dataset file not found: {error}")
    st.stop()


# Prepare the AQI dataset
df['Date'] = pd.to_datetime(
    df['Date'],
    errors='coerce'
)

df['AQI'] = pd.to_numeric(
    df['AQI'],
    errors='coerce'
)

# Identify valid and invalid AQI observations
valid_aqi_df = df[
    df['AQI'].between(0, 500)
].copy()

invalid_aqi_df = df[
    df['AQI'].notna() &
    ~df['AQI'].between(0, 500)
].copy()


# Display the dashboard overview
st.header("Air Quality Overview")

total_records = len(df)
total_cities = df['City'].nunique()
average_aqi = valid_aqi_df['AQI'].mean()
total_forecast_records = len(forecast_df)

# Display overview metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total AQI Records",
        value=f"{total_records:,}"
    )

with col2:
    st.metric(
        label="Cities Covered",
        value=total_cities
    )

with col3:
    st.metric(
        label="Average AQI",
        value=f"{average_aqi:.2f}"
        if pd.notna(average_aqi)
        else "N/A"
    )

with col4:
    st.metric(
        label="Forecast Records",
        value=total_forecast_records
    )

st.divider()


# City-wise AQI analysis
st.header("City-wise Air Quality Analysis")

available_cities = sorted(
    valid_aqi_df['City'].dropna().unique()
)

if not available_cities:
    st.warning("No cities have valid AQI observations.")
    st.stop()

# Select a city
selected_city = st.selectbox(
    "Select a City",
    available_cities
)

# Filter valid records for the selected city
city_data = valid_aqi_df[
    valid_aqi_df['City'] == selected_city
].copy()

city_data = city_data.dropna(
    subset=['Date', 'AQI']
).sort_values('Date')

# Calculate city statistics
city_average_aqi = city_data['AQI'].mean()
city_max_aqi = city_data['AQI'].max()
city_min_aqi = city_data['AQI'].min()

# Display city statistics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Average AQI",
        value=f"{city_average_aqi:.2f}"
        if pd.notna(city_average_aqi)
        else "N/A"
    )

with col2:
    st.metric(
        label="Maximum AQI",
        value=f"{city_max_aqi:.2f}"
        if pd.notna(city_max_aqi)
        else "N/A"
    )

with col3:
    st.metric(
        label="Minimum AQI",
        value=f"{city_min_aqi:.2f}"
        if pd.notna(city_min_aqi)
        else "N/A"
    )


# Display historical AQI trend
st.subheader(
    f"Historical AQI Trend - {selected_city}"
)

if not city_data.empty:

    fig = px.line(
        city_data,
        x='Date',
        y='AQI',
        title=f"Daily AQI Trend - {selected_city}",
        labels={
            'Date': 'Date',
            'AQI': 'Air Quality Index'
        }
    )

    fig.update_layout(
        template="plotly_dark",
        height=450,
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.warning("No historical AQI data available for this city.")

st.divider()


# AQI data quality check
st.header("AQI Data Quality Check")

invalid_count = len(invalid_aqi_df)

st.metric(
    label="Records Outside the Standard AQI Range",
    value=f"{invalid_count:,}"
)

if invalid_count > 0:

    st.warning(
        "Some AQI observations are outside the standard "
        "Indian AQI range of 0–500. Review these records."
    )

    st.dataframe(
        invalid_aqi_df,
        use_container_width=True
    )

else:
    st.success(
        "All available AQI observations are within the "
        "standard range of 0–500."
    )

st.divider()


# Display city-wise forecast information
st.header("City-wise AQI Forecast")

if not forecast_df.empty:

    forecast_df['Date'] = pd.to_datetime(
        forecast_df['Date'],
        errors='coerce'
    )

    forecast_df['Predicted_AQI'] = pd.to_numeric(
        forecast_df['Predicted_AQI'],
        errors='coerce'
    )

    forecast_chart_data = forecast_df.dropna(
        subset=['Date', 'Predicted_AQI']
    )

    if not forecast_chart_data.empty:

        forecast_fig = px.line(
            forecast_chart_data,
            x='Date',
            y='Predicted_AQI',
            color='City',
            markers=True,
            title="Monthly AQI Forecast Across Cities",
            labels={
                'Date': 'Forecast Date',
                'Predicted_AQI': 'Predicted AQI'
            }
        )

        forecast_fig.update_layout(
            template="plotly_dark",
            height=450,
            hovermode="x unified"
        )

        st.plotly_chart(
            forecast_fig,
            use_container_width=True
        )

    else:
        st.warning("No valid forecast records are available.")

else:
    st.warning("Forecast dataset is empty.")

st.divider()


# Display consolidated city insights
st.header("City-wise Insights Report")

if not insights_df.empty:

    st.dataframe(
        insights_df,
        use_container_width=True
    )

else:
    st.info("No city insight records are available.")

st.divider()


# Display pollutant analysis
st.header("Pollutant Analysis")

if not pollutant_df.empty:

    st.dataframe(
        pollutant_df,
        use_container_width=True
    )

else:
    st.info("No pollutant analysis records are available.")

st.divider()


# Display model evaluation results
st.header("Forecast Model Evaluation")

if not metrics_df.empty:

    st.dataframe(
        metrics_df,
        use_container_width=True
    )

else:
    st.info("No model evaluation records are available.")

st.divider()


# Dashboard footer
st.caption(
    "AeroWatch | Smart Air Quality Analytics & Forecasting "
    "for Indian Cities | Historical dataset: 2015–2020"
)
