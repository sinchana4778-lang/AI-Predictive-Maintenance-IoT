def generate_alerts(y_pred):
    print("\n🚨 Checking for failures...\n")

    for i, pred in enumerate(y_pred):
        if pred == 1:
            print(f"⚠️ ALERT: Machine failure predicted at index {i}")
        else:
            print(f"✅ Machine normal at index {i}")