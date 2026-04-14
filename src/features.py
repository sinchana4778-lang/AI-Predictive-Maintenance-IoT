def feature_engineering(df):
    print("⚙️ Creating new features...")

    # Temperature change (trend)
    df['temp_diff'] = df['temperature'].diff().fillna(0)

    # Rolling average of vibration
    df['vibration_avg'] = df['vibration'].rolling(3).mean().fillna(0)

    print("✅ Features created")
    return df