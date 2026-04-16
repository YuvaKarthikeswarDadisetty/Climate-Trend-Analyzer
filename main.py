"""
🌍 Climate Trend Analyzer - Main Pipeline

This script runs the complete pipeline:
1. Data Loading
2. Preprocessing
3. Exploratory Data Analysis (EDA)
4. Trend Analysis
5. Anomaly Detection
6. Forecasting (ARIMA)
7. Insights Generation
"""

from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.eda import perform_eda
from src.trend_analysis import analyze_trends
from src.anomaly_detection import detect_anomalies
from src.forecasting import forecast_temperature
from src.insights import generate_insights


def main():
    print("\n🚀 Starting Climate Trend Analyzer Pipeline...\n")

    # Step 1: Load Data
    df = load_data("data/climate_data.csv")

    if df is None:
        print("❌ Pipeline stopped due to data loading issue.")
        return

    # Step 2: Preprocess Data
    df = preprocess_data(df)

    # Step 3: Exploratory Data Analysis
    perform_eda(df)

    # Step 4: Trend Analysis
    df = analyze_trends(df)

    # Step 5: Anomaly Detection
    anomalies = detect_anomalies(df)

    # Step 6: Forecasting
    forecast = forecast_temperature(df)

    # Step 7: Insights Generation
    insights = generate_insights(df, anomalies, forecast)

    print("\n🎉 Pipeline completed successfully!")
    print("📁 Check 'outputs/' folder for results.\n")


if __name__ == "__main__":
    main()