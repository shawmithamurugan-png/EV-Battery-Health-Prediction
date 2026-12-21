import pandas as pd

data = pd.read_csv(
    "dataset/cs2_33_validated_soh_candidates.csv"
)

data["Start_Time"] = pd.to_datetime(
    data["Start_Time"]
)

data = data.sort_values("Start_Time").reset_index(drop=True)

print("FIRST 5 RECORDS:")
print(data[[
    "Global_Cycle",
    "Start_Time",
    "Discharge_Capacity_Ah",
    "SOH_Percentage"
]].head().to_string(index=False))

print("\nLAST 5 RECORDS:")
print(data[[
    "Global_Cycle",
    "Start_Time",
    "Discharge_Capacity_Ah",
    "SOH_Percentage"
]].tail().to_string(index=False))

print("\nGlobal cycle order correct:",
      data["Global_Cycle"].is_monotonic_increasing)

print("Duplicate global cycle IDs:",
      data["Global_Cycle"].duplicated().sum())

print("Total records:", len(data))