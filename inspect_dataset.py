import pandas as pd

file_path = "dataset/CS2_33_1_10_11.xlsx"

data = pd.read_excel(
    file_path,
    sheet_name="Channel_1-006"
)

cycle_capacity = data.groupby("Cycle_Index")[
    "Discharge_Capacity(Ah)"
].max()

print("DISCHARGE CAPACITY FOR EACH CYCLE:")
print(cycle_capacity)