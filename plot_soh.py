import pandas as pd
import matplotlib

# Use a backend that saves graphs without opening a window
matplotlib.use("Agg")

import matplotlib.pyplot as plt

# Read SOH dataset
data = pd.read_csv(
    "dataset/cs2_33_soh_review.csv"
)

data["SOH_Percentage"] = pd.to_numeric(
    data["SOH_Percentage"],
    errors="coerce"
)

data = data.dropna(
    subset=["SOH_Percentage"]
)

data = data.sort_values("Start_Time")

# Create graph
plt.figure(figsize=(10, 5))

plt.plot(
    data["Global_Cycle"],
    data["SOH_Percentage"],
    marker=".",
    linewidth=1
)

plt.title("EV Battery State of Health")
plt.xlabel("Chronological Cycle Record")
plt.ylabel("SOH (%)")

plt.grid(True)
plt.tight_layout()

# Save graph
plt.savefig(
    "dataset/soh_trend.png",
    dpi=300
)

plt.close()

print("SOH graph created successfully!")
print("Location: dataset/soh_trend.png")