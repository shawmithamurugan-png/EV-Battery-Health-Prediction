import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

data = pd.read_csv(
    "dataset/ann_balanced_test_predictions.csv"
)

plt.figure(figsize=(8, 6))

plt.scatter(
    data["Actual_SOH"],
    data["Predicted_SOH"]
)

# Perfect prediction reference line
minimum = min(
    data["Actual_SOH"].min(),
    data["Predicted_SOH"].min()
)

maximum = max(
    data["Actual_SOH"].max(),
    data["Predicted_SOH"].max()
)

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)

plt.xlabel("Actual SOH (%)")
plt.ylabel("Predicted SOH (%)")

plt.title("Actual vs Predicted Battery SOH")

plt.grid(True)
plt.tight_layout()

plt.savefig(
    "dataset/actual_vs_predicted.png",
    dpi=300
)

plt.close()

print("Prediction graph created successfully!")
print("Saved: dataset/actual_vs_predicted.png")