import pandas as pd

def preprocess_data(df):

    print("\n🔍 Initial Data Info:")
    print(df.info())

    # Convert date column
    df['date'] = pd.to_datetime(df['date'])

    # Sort by date
    df = df.sort_values(by='date')

    # Reset index
    df = df.reset_index(drop=True)

    # Check missing values
    print("\n📉 Missing Values:")
    print(df.isnull().sum())

    # Handle missing values (if any)
    df = df.fillna(method='ffill')

    # Create new features
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day

    print("\n✅ Data preprocessing completed")

    return df