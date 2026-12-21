import pandas as pd
from pathlib import Path

folder = Path("dataset")

for file in sorted(folder.glob("*.xlsx")):

    data = pd.read_excel(
        file,
        sheet_name="Channel_1-006"
    )

    complete = 0
    partial = 0
    missing = 0

    for cycle_no, cycle in data.groupby("Cycle_Index"):

        discharge = cycle[cycle["Current(A)"] < -0.1]

        if discharge.empty:
            missing += 1
            continue

        minimum_voltage = discharge["Voltage(V)"].min()

        if minimum_voltage <= 2.8:
            complete += 1
        else:
            partial += 1

    print("\nFile:", file.name)
    print("Complete discharge candidates:", complete)
    print("Partial discharge candidates:", partial)
    print("No discharge recorded:", missing)