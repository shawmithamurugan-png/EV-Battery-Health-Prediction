import pandas as pd

file_path = "dataset/CS2_33_1_10_11.xlsx"

data = pd.read_excel(
    file_path,
    sheet_name="Channel_1-006"
)

# Find minimum and maximum capacity for each cycle
cycle_data = data.groupby("Cycle_Index")[
    "Discharge_Capacity(Ah)"
].agg(["min", "max"])

# Estimate individual cycle capacity
cycle_data["Estimated_Cycle_Capacity"] = (
    cycle_data["max"].diff()
)

cycle_data.iloc[0, 2] = cycle_data.iloc[0]["max"]

print("CAPACITY ANALYSIS:")
print(cycle_data)