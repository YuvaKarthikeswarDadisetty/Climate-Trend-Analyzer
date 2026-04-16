import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

def forecast_temperature(df):

    print("\n🔮 Performing Forecasting (ARIMA)...")

    # Set date as index
    df = df.set_index('date')

    # Use only temperature column
    series = df['temperature']

    # Build ARIMA model (simple version)
    model = ARIMA(series, order=(5,1,0))
    model_fit = model.fit()

    # Forecast next 30 days
    forecast = model_fit.forecast(steps=30)

    # Plot
    plt.figure()
    plt.plot(series[-200:], label="Historical Data")
    plt.plot(forecast, label="Forecast", linestyle='dashed')

    plt.title("Temperature Forecast (Next 30 Days)")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.legend()

    plt.savefig("outputs/forecast.png")
    plt.show()

    print("✅ Forecasting completed")

    return forecast