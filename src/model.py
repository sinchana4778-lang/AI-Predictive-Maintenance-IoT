from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

def train_model(df):
    print("🤖 Training model...")

    # Features (X) and target (y)
    X = df.drop('failure', axis=1)
    y = df['failure']

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Model
    model = RandomForestClassifier()

    # Train
    model.fit(X_train, y_train)

    print("✅ Model trained")

    return model, X_test, y_test


def predict(model, X):
    print("🔮 Predicting failures...")
    predictions = model.predict(X)
    return predictions