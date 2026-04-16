import matplotlib.pyplot as plt

def analyze_trends(df):

    print("\n📈 Performing Trend Analysis...")

    # Moving Average (7-day)
    df['temp_ma_7'] = df['temperature'].rolling(window=7).mean()

    # Moving Average (30-day)
    df['temp_ma_30'] = df['temperature'].rolling(window=30).mean()

    # Plot original vs smoothed
    plt.figure()
    plt.plot(df['date'], df['temperature'], label='Original', alpha=0.5)
    plt.plot(df['date'], df['temp_ma_7'], label='7-day MA')
    plt.plot(df['date'], df['temp_ma_30'], label='30-day MA')

    plt.title("Temperature Trend with Moving Averages")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.legend()

    plt.savefig("outputs/trend_analysis.png")
    plt.show()

    print("✅ Trend Analysis Completed")

    return df