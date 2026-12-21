import pandas as pd
from pathlib import Path

folder = Path("dataset")
files = list(folder.glob("*.xlsx"))

summary = []

for file in files:

    data = pd.read_excel(
        file,
        sheet_name="Channel_1-006"
    )

    data["Date_Time"] = pd.to_datetime(data["Date_Time"])

    data = data.sort_values("Date_Time")

    cycles = data.groupby("Cycle_Index")

    first_cycle = cycles.get_group(data["Cycle_Index"].iloc[0])
    last_cycle = cycles.get_group(data["Cycle_Index"].iloc[-1])

    summary.append({
        "File": file.name,
        "Start": data["Date_Time"].min(),
        "End": data["Date_Time"].max(),
        "Total_Cycles": data["Cycle_Index"].nunique(),
        "First_Cycle_Capacity": (
            first_cycle["Discharge_Capacity(Ah)"].max()
            - first_cycle["Discharge_Capacity(Ah)"].min()
        ),
        "Last_Cycle_Capacity": (
            last_cycle["Discharge_Capacity(Ah)"].max()
            - last_cycle["Discharge_Capacity(Ah)"].min()
        )
    })

result = pd.DataFrame(summary)
result = result.sort_values("Start")

print(result.to_string(index=False))