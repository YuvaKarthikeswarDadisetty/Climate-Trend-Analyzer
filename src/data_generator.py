import pandas as pd
import numpy as np

def generate_climate_data():

    # Create date range (10 years daily data)
    dates = pd.date_range(start="2010-01-01", end="2020-12-31", freq='D')

    n = len(dates)

    # Base temperature (increasing trend over years)
    base_temp = 25 + 0.02 * np.arange(n)

    # Seasonal variation (sin wave)
    seasonal_temp = 10 * np.sin(2 * np.pi * dates.dayofyear / 365)

    # Random noise
    noise = np.random.normal(0, 2, n)

    temperature = base_temp + seasonal_temp + noise

    # Rainfall simulation
    rainfall = np.random.gamma(shape=2, scale=2, size=n)

    # Add seasonal rainfall (monsoon effect)
    rainfall += 5 * np.sin(2 * np.pi * dates.dayofyear / 365)

    # Humidity simulation
    humidity = 50 + 20 * np.sin(2 * np.pi * dates.dayofyear / 365)

    # Create DataFrame
    df = pd.DataFrame({
        "date": dates,
        "temperature": temperature,
        "rainfall": rainfall,
        "humidity": humidity
    })

    # Introduce anomalies (extreme heat events)
    anomaly_indices = np.random.choice(n, size=50, replace=False)
    df.loc[anomaly_indices, 'temperature'] += 10

    return df


if __name__ == "__main__":
    df = generate_climate_data()
    df.to_csv("data/climate_data.csv", index=False)
    print("Dataset generated successfully!")