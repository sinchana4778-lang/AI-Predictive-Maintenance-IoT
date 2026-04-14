from src.alert import generate_alerts
from src.visualize import plot_results
from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.features import feature_engineering
from src.model import train_model, predict
from src.evaluate import evaluate_model

# Step 1: Load data
df = load_data("data/sensor_data.csv")

# Step 2: Preprocess
df = preprocess_data(df)

# Step 3: Feature Engineering
df = feature_engineering(df)

# Step 4: Train model
model, X_test, y_test = train_model(df)

# Step 5: Predict
y_pred = predict(model, X_test)

# Step 6: Evaluate
evaluate_model(y_test, y_pred)
plot_results(y_test, y_pred)
generate_alerts(y_pred)