import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda(df):

    print("\n📊 Performing EDA...")

    # Set style
    sns.set_style("whitegrid")

    # 1. Temperature Trend Over Time
    plt.figure()
    plt.plot(df['date'], df['temperature'])
    plt.title("Temperature Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.savefig("outputs/temperature_trend.png")
    plt.show()

    # 2. Rainfall Trend
    plt.figure()
    plt.plot(df['date'], df['rainfall'])
    plt.title("Rainfall Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Rainfall")
    plt.savefig("outputs/rainfall_trend.png")
    plt.show()

    # 3. Monthly Average Temperature
    monthly_temp = df.groupby('month')['temperature'].mean()

    plt.figure()
    monthly_temp.plot(kind='bar')
    plt.title("Average Monthly Temperature")
    plt.xlabel("Month")
    plt.ylabel("Temperature")
    plt.savefig("outputs/monthly_temp.png")
    plt.show()

    # 4. Correlation Heatmap
    plt.figure()
    sns.heatmap(df[['temperature', 'rainfall', 'humidity']].corr(), annot=True)
    plt.title("Correlation Heatmap")
    plt.savefig("outputs/correlation.png")
    plt.show()

    print("✅ EDA Completed")