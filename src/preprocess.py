def preprocess_data(df):
    print("🔄 Preprocessing data...")

    # Remove missing values (if any)
    df = df.dropna()

    print("✅ Data cleaned")
    return df