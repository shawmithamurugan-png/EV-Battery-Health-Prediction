import pandas as pd

data = pd.read_csv("dataset/cs2_33_soh_review.csv")

data["SOH_Percentage"] = pd.to_numeric(
    data["SOH_Percentage"], errors="coerce"
)

data = data.dropna(subset=["SOH_Percentage"])
data = data.sort_values("Start_Time").reset_index(drop=True)

data["Previous_SOH"] = data["SOH_Percentage"].shift(1)
data["Next_SOH"] = data["SOH_Percentage"].shift(-1)

spikes = data[
    (data["Previous_SOH"] - data["SOH_Percentage"] >= 5) &
    (data["Next_SOH"] - data["SOH_Percentage"] >= 5)
]

print("POSSIBLE SOH SPIKES:")
print(spikes[[
    "Global_Cycle",
    "Source_File",
    "Local_Cycle",
    "Discharge_Capacity_Ah",
    "SOH_Percentage",
    "Previous_SOH",
    "Next_SOH",
    "Discharge_Rows"
]].to_string(index=False))

print("\nTotal possible spikes:", len(spikes))