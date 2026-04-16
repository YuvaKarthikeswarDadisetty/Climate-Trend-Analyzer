import pandas as pd
import matplotlib.pyplot as plt

def detect_anomalies(df):

    print("\n🚨 Detecting Anomalies...")

    # Temperature anomaly threshold (Z-score method)
    temp_mean = df['temperature'].mean()
    temp_std = df['temperature'].std()

    df['temp_anomaly'] = (df['temperature'] - temp_mean) / temp_std

    # Mark anomalies (Z-score > 2 or < -2)
    anomalies = df[(df['temp_anomaly'] > 2) | (df['temp_anomaly'] < -2)]

    print(f"⚠️ Total anomalies detected: {len(anomalies)}")

    # Plot anomalies
    plt.figure()
    plt.plot(df['date'], df['temperature'], label="Temperature")
    plt.scatter(anomalies['date'], anomalies['temperature'], color='red', label="Anomalies")

    plt.title("Temperature Anomaly Detection")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.legend()

    plt.savefig("outputs/anomalies.png")
    plt.show()

    # Save anomalies
    anomalies.to_csv("outputs/anomaly_report.csv", index=False)

    print("✅ Anomaly detection completed")

    return anomalies