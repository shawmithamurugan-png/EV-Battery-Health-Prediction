import pandas as pd
import numpy as np
from pathlib import Path

folder = Path("dataset")

# Load validated SOH records
labels = pd.read_csv(
    folder / "cs2_33_validated_soh_candidates.csv"
)

all_features = []
file_cache = {}

for _, row in labels.iterrows():

    filename = row["File"]
    cycle_no = int(row["Cycle"])

    # Read each Excel file only once
    if filename not in file_cache:
        file_cache[filename] = pd.read_excel(
            folder / filename,
            sheet_name="Channel_1-006"
        )

    raw = file_cache[filename]

    # Select the required battery cycle
    cycle = raw[
        raw["Cycle_Index"] == cycle_no
    ]

    # Use charging measurements only
    charge = cycle[
        cycle["Current(A)"] > 0
    ]

    if charge.empty:
        continue

    resistance = charge[
        charge["Internal_Resistance(Ohm)"] > 0
    ]

    features = {
        "Global_Cycle": row["Global_Cycle"],

        "Charge_Capacity_Ah": (
            charge["Charge_Capacity(Ah)"].max()
            - charge["Charge_Capacity(Ah)"].min()
        ),

        "Charge_Energy_Wh": (
            charge["Charge_Energy(Wh)"].max()
            - charge["Charge_Energy(Wh)"].min()
        ),

        "Charge_Duration_s": (
            charge["Test_Time(s)"].max()
            - charge["Test_Time(s)"].min()
        ),

        "Average_Voltage_V": charge["Voltage(V)"].mean(),

        "Maximum_Voltage_V": charge["Voltage(V)"].max(),

        "Average_Current_A": charge["Current(A)"].mean(),

        "Average_Internal_Resistance": (
            resistance["Internal_Resistance(Ohm)"].mean()
            if not resistance.empty else np.nan
        ),

        # Prediction target
        "SOH_Percentage": row["SOH_Percentage"]
    }

    all_features.append(features)

# Create feature dataset
result = pd.DataFrame(all_features)

# Save the file
result.to_csv(
    folder / "model_features.csv",
    index=False
)

print("MODEL FEATURE DATASET CREATED!")

print("\nDataset Shape:")
print(result.shape)

print("\nColumn Names:")
print(result.columns.tolist())

print("\nMissing Values:")
print(result.isnull().sum())

print("\nFirst 5 Records:")
print(result.head())

print("\nSaved: dataset/model_features.csv")