import pandas as pd
from pathlib import Path

folder = Path("dataset")
files = list(folder.glob("*.xlsx"))

all_cycles = []

for file in files:

    data = pd.read_excel(
        file,
        sheet_name="Channel_1-006"
    )

    data["Date_Time"] = pd.to_datetime(
        data["Date_Time"],
        errors="coerce"
    )

    for cycle_no, cycle in data.groupby("Cycle_Index"):

        cycle = cycle.sort_values("Date_Time")

        discharge = cycle[
            cycle["Current(A)"] < -0.1
        ]

        if discharge.empty:
            capacity = None
            min_voltage = None
            status = "No discharge"

        else:
            capacity = (
                discharge["Discharge_Capacity(Ah)"].max()
                - discharge["Discharge_Capacity(Ah)"].min()
            )

            min_voltage = discharge["Voltage(V)"].min()

            if min_voltage <= 2.8 and capacity > 0:
                status = "Complete candidate"
            else:
                status = "Partial or needs review"

        all_cycles.append({
            "Source_File": file.name,
            "Local_Cycle": cycle_no,
            "Start_Time": cycle["Date_Time"].min(),
            "End_Time": cycle["Date_Time"].max(),
            "Discharge_Capacity_Ah": capacity,
            "Minimum_Discharge_Voltage": min_voltage,
            "Discharge_Rows": len(discharge),
            "Status": status
        })

# Create combined cycle table
result = pd.DataFrame(all_cycles)

# Arrange by actual recording date
result = result.sort_values("Start_Time").reset_index(drop=True)

# Assign a unique chronological cycle ID
result.insert(
    0,
    "Global_Cycle",
    range(1, len(result) + 1)
)

# Save the combined review file
result.to_csv(
    folder / "cs2_33_cycle_summary_review.csv",
    index=False
)

print("COMBINED DATASET CREATED")
print("Total cycle records:", len(result))
print("\nStatus summary:")
print(result["Status"].value_counts())

print("\nFirst 5 records:")
print(result.head())

print("\nSaved as:")
print("dataset/cs2_33_cycle_summary_review.csv")