import matplotlib.pyplot as plt

def plot_results(y_true, y_pred):
    print("📊 Generating visualization...")

    plt.figure()

    plt.plot(y_true.values, label='Actual', marker='o')
    plt.plot(y_pred, label='Predicted', marker='x')

    plt.title("Failure Prediction (Actual vs Predicted)")
    plt.xlabel("Sample Index")
    plt.ylabel("Failure (0/1)")
    plt.legend()

    plt.savefig("outputs/prediction_plot.png")
    plt.show()

    print("✅ Graph saved in outputs/")