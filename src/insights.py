def generate_insights(df, anomalies, forecast):

    print("\n📊 Generating Insights...\n")

    insights = []

    # 1. Temperature Trend
    avg_temp = df['temperature'].mean()
    insights.append(f"Average temperature over dataset: {avg_temp:.2f}°C")

    # 2. Max Temperature
    max_temp = df['temperature'].max()
    insights.append(f"Maximum recorded temperature: {max_temp:.2f}°C")

    # 3. Rainfall Insight
    avg_rain = df['rainfall'].mean()
    insights.append(f"Average rainfall: {avg_rain:.2f}")

    # 4. Anomaly Insight
    insights.append(f"Total anomalies detected: {len(anomalies)}")

    # 5. Forecast Insight
    future_avg = forecast.mean()
    insights.append(f"Predicted average future temperature: {future_avg:.2f}°C")

    # Print insights
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight}")

    # Save to file
    with open("outputs/report.txt", "w") as f:
        for insight in insights:
            f.write(insight + "\n")

    print("\n✅ Report generated successfully")

    return insights