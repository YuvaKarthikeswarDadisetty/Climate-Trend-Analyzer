import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import requests
from statsmodels.tsa.arima.model import ARIMA

# --------------------------
# PAGE CONFIG
# --------------------------
st.set_page_config(page_title="Climate Dashboard", layout="wide")

# --------------------------
# DARK + GOLD THEME
# --------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0e0e0e;
    color: #FFD700;
}
h1, h2, h3 {
    color: #FFD700;
}
.metric-box {
    background-color: #1a1a1a;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    border: 1px solid #FFD700;
}
</style>
""", unsafe_allow_html=True)

st.title("🌍 Climate Trend Analyzer - Ultimate Dashboard")

# --------------------------
# LOAD DATA
# --------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/climate_data.csv")
    df['date'] = pd.to_datetime(df['date'])

    # Simulate cities + coordinates
    cities = ["Bangalore", "Mumbai", "Delhi", "Chennai"]
    lat = [12.97, 19.07, 28.61, 13.08]
    lon = [77.59, 72.87, 77.20, 80.27]

    df['city'] = np.random.choice(cities, size=len(df))

    coord_map = dict(zip(cities, zip(lat, lon)))
    df['lat'] = df['city'].apply(lambda x: coord_map[x][0])
    df['lon'] = df['city'].apply(lambda x: coord_map[x][1])

    return df

df = load_data()

# --------------------------
# SIDEBAR FILTERS
# --------------------------
st.sidebar.header("🔧 Controls")

city = st.sidebar.selectbox("Select City", df['city'].unique())

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df['date'].dt.year.min()),
    int(df['date'].dt.year.max()),
    (2012, 2018)
)

df_filtered = df[
    (df['city'] == city) &
    (df['date'].dt.year >= year_range[0]) &
    (df['date'].dt.year <= year_range[1])
]

# --------------------------
# KPI CARDS
# --------------------------
col1, col2, col3 = st.columns(3)

col1.markdown(f"<div class='metric-box'>🌡 Avg Temp<br>{df_filtered['temperature'].mean():.2f}</div>", unsafe_allow_html=True)
col2.markdown(f"<div class='metric-box'>🌧 Rainfall<br>{df_filtered['rainfall'].mean():.2f}</div>", unsafe_allow_html=True)
col3.markdown(f"<div class='metric-box'>💧 Humidity<br>{df_filtered['humidity'].mean():.2f}</div>", unsafe_allow_html=True)

# --------------------------
# 🌍 MAP VISUALIZATION
# --------------------------
st.subheader("🌍 City Climate Map")

map_fig = px.scatter_mapbox(
    df,
    lat="lat",
    lon="lon",
    color="temperature",
    size="temperature",
    hover_name="city",
    zoom=4,
)

map_fig.update_layout(
    mapbox_style="carto-darkmatter",
    template="plotly_dark",
)

st.plotly_chart(map_fig, use_container_width=True)

# --------------------------
# 📊 MULTI-CITY COMPARISON
# --------------------------
st.subheader("📊 Multi-City Temperature Comparison")

multi_fig = px.line(
    df.groupby(['date', 'city'])['temperature'].mean().reset_index(),
    x='date',
    y='temperature',
    color='city'
)

multi_fig.update_layout(template="plotly_dark", font_color="#FFD700")

st.plotly_chart(multi_fig, use_container_width=True)

# --------------------------
# 📈 TEMPERATURE TREND
# --------------------------
st.subheader("📈 Temperature Trend")

fig = px.line(df_filtered, x='date', y='temperature')
fig.update_layout(template="plotly_dark", font_color="#FFD700")

st.plotly_chart(fig, use_container_width=True)

# --------------------------
# 🚨 ANOMALY DETECTION
# --------------------------
st.subheader("🚨 Anomaly Detection")

mean = df_filtered['temperature'].mean()
std = df_filtered['temperature'].std()

df_filtered['z'] = (df_filtered['temperature'] - mean) / std
anomalies = df_filtered[df_filtered['z'].abs() > 2]

anom_fig = px.scatter(
    df_filtered,
    x='date',
    y='temperature',
    color=df_filtered['z'].abs() > 2
)

anom_fig.update_layout(template="plotly_dark", font_color="#FFD700")

st.plotly_chart(anom_fig, use_container_width=True)

st.write(f"⚠️ Total anomalies: {len(anomalies)}")

# --------------------------
# 🔮 FORECASTING
# --------------------------
st.subheader("🔮 Forecast")

series = df_filtered.set_index('date')['temperature']

model = ARIMA(series, order=(5,1,0))
model_fit = model.fit()

forecast = model_fit.forecast(steps=30)

forecast_df = forecast.reset_index()
forecast_df.columns = ['date', 'temperature']

forecast_fig = px.line()

forecast_fig.add_scatter(x=series[-200:].index, y=series[-200:], name="History")
forecast_fig.add_scatter(x=forecast_df['date'], y=forecast_df['temperature'], name="Forecast")

forecast_fig.update_layout(template="plotly_dark", font_color="#FFD700")

st.plotly_chart(forecast_fig, use_container_width=True)

# --------------------------
# 🌦 LIVE WEATHER
# --------------------------
st.subheader("🌦 Live Weather")

def get_weather(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    data = requests.get(url).json()
    return data['current_weather']

coords = df_filtered[['lat','lon']].iloc[0]
weather = get_weather(coords['lat'], coords['lon'])

st.write(f"🌡 Temp: {weather['temperature']}°C")
st.write(f"💨 Wind: {weather['windspeed']} km/h")

# --------------------------
# 🤖 AI INSIGHTS GENERATOR
# --------------------------
st.subheader("🤖 AI Insights")

def generate_ai_insights(df, anomalies, forecast):
    insights = []

    insights.append(f"Average temperature is {df['temperature'].mean():.2f}°C.")
    insights.append(f"{len(anomalies)} anomalies detected indicating extreme events.")
    insights.append(f"Forecast suggests temperature around {forecast.mean():.2f}°C.")

    return insights

ai_insights = generate_ai_insights(df_filtered, anomalies, forecast)

for i in ai_insights:
    st.success(i)

# --------------------------
# 📥 DOWNLOAD REPORT
# --------------------------
st.subheader("📥 Download Report")

report = "\n".join(ai_insights)

st.download_button(
    label="Download Report",
    data=report,
    file_name="climate_report.txt"
)

# --------------------------
# 📄 DATA PREVIEW
# --------------------------
st.subheader("📄 Data Preview")
st.dataframe(df_filtered.head())