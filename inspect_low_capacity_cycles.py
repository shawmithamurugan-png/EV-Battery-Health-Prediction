import pandas as pd
from pathlib import Path

folder = Path("dataset")

for file in sorted(folder.glob("*.xlsx")):

    data = pd.read_excel(
        file,
        sheet_name="Channel_1-006"
    )

    summary = data.groupby("Cycle_Index").agg(
        Min_Capacity=("Discharge_Capacity(Ah)", "min"),
        Max_Capacity=("Discharge_Capacity(Ah)", "max"),
        Rows=("Discharge_Capacity(Ah)", "size"),
        Steps=("Step_Index", "nunique")
    )

    summary["Cycle_Capacity"] = (
        summary["Max_Capacity"] - summary["Min_Capacity"]
    )

    suspicious = summary[
        summary["Cycle_Capacity"] < 0.25
    ]

    if not suspicious.empty:
        print("\nFILE:", file.name)
        print(suspicious)