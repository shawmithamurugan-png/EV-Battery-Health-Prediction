import pandas as pd
from pathlib import Path

folder = Path("dataset")

# Read SOH data
data = pd.read_csv(
    folder / "cs2_33_soh_review.csv"
)

data["SOH_Percentage"] = pd.to_numeric(
    data["SOH_Percentage"],
    errors="coerce"
)

data = data.dropna(
    subset=["SOH_Percentage"]
)

data = data.sort_values("Start_Time").reset_index(drop=True)

# Find possible spikes
data["Previous_SOH"] = data["SOH_Percentage"].shift(1)
data["Next_SOH"] = data["SOH_Percentage"].shift(-1)

spikes = data[
    (data["Previous_SOH"] - data["SOH_Percentage"] >= 5) &
    (data["Next_SOH"] - data["SOH_Percentage"] >= 5)
]

results = []
file_cache = {}

for _, row in spikes.iterrows():

    filename = row["Source_File"]
    cycle_no = int(row["Local_Cycle"])

    if filename not in file_cache:
        file_cache[filename] = pd.read_excel(
            folder / filename,
            sheet_name="Channel_1-006"
        )

    raw = file_cache[filename]

    cycle = raw[
        raw["Cycle_Index"] == cycle_no
    ]

    # Charging measurements
    charge = cycle[
        cycle["Current(A)"] > 0.1
    ]

    # Discharging measurements
    discharge = cycle[
        cycle["Current(A)"] < -0.1
    ]

    charge_capacity = (
        charge["Charge_Capacity(Ah)"].max()
        - charge["Charge_Capacity(Ah)"].min()
    ) if not charge.empty else 0

    discharge_capacity = (
        discharge["Discharge_Capacity(Ah)"].max()
        - discharge["Discharge_Capacity(Ah)"].min()
    ) if not discharge.empty else 0

    high_voltage_rows = charge[
        charge["Voltage(V)"] >= 4.19
    ]

    results.append({
        "Global_Cycle": row["Global_Cycle"],
        "Local_Cycle": cycle_no,
        "SOH": round(row["SOH_Percentage"], 2),
        "Charge_Ah": round(charge_capacity, 4),
        "Discharge_Ah": round(discharge_capacity, 4),
        "High_Voltage_Charge_Rows": len(high_voltage_rows)
    })

result = pd.DataFrame(results)

print("CHARGING AND DISCHARGING AUDIT")
print(result.to_string(index=False))

result.to_csv(
    folder / "spike_charging_audit.csv",
    index=False
)

print("\nAudit saved successfully!")