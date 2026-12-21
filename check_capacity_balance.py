import pandas as pd
from pathlib import Path

folder = Path("dataset")
files = list(folder.glob("*.xlsx"))

records = []

for file in files:

    data = pd.read_excel(
        file,
        sheet_name="Channel_1-006"
    )

    data["Date_Time"] = pd.to_datetime(data["Date_Time"])

    for cycle_no, cycle in data.groupby("Cycle_Index"):

        charge_capacity = (
            cycle["Charge_Capacity(Ah)"].max()
            - cycle["Charge_Capacity(Ah)"].min()
        )

        discharge_capacity = (
            cycle["Discharge_Capacity(Ah)"].max()
            - cycle["Discharge_Capacity(Ah)"].min()
        )

        difference = abs(
            charge_capacity - discharge_capacity
        )

        percentage_difference = (
            difference / max(charge_capacity, discharge_capacity) * 100
            if max(charge_capacity, discharge_capacity) > 0
            else 0
        )

        records.append({
            "File": file.name,
            "Local_Cycle": cycle_no,
            "Start_Time": cycle["Date_Time"].min(),
            "Charge_Ah": charge_capacity,
            "Discharge_Ah": discharge_capacity,
            "Difference_Percent": percentage_difference
        })

result = pd.DataFrame(records)

result = result.sort_values("Start_Time")

result.insert(
    0,
    "Global_Cycle",
    range(1, len(result) + 1)
)

result.to_csv(
    folder / "capacity_balance_review.csv",
    index=False
)

print("TOTAL CYCLE RECORDS:", len(result))

print("\nLARGEST CAPACITY DIFFERENCES:")
print(
    result.sort_values(
        "Difference_Percent",
        ascending=False
    ).head(15).to_string(index=False)
)

print("\nBALANCE REVIEW FILE SAVED!")
