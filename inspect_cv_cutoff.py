import pandas as pd
from pathlib import Path

folder = Path("dataset")

validation = pd.read_csv(
    folder / "full_cycle_validation.csv"
)

review = validation[
    validation["Status"] == "Needs review"
]

file_cache = {}

for _, row in review.iterrows():

    filename = row["Source_File"]
    cycle_no = row["Local_Cycle"]

    if filename not in file_cache:
        file_cache[filename] = pd.read_excel(
            folder / filename,
            sheet_name="Channel_1-006"
        )

    data = file_cache[filename]

    cycle = data[
        data["Cycle_Index"] == cycle_no
    ]

    charging = cycle[
        cycle["Current(A)"] > 0
    ]

    high_voltage = charging[
        charging["Voltage(V)"] >= 4.19
    ]

    print("\nFILE:", filename)
    print("CYCLE:", cycle_no)

    print(
        "Maximum charging voltage:",
        charging["Voltage(V)"].max()
    )

    print(
        "Rows at voltage >= 4.19 V:",
        len(high_voltage)
    )

    if not high_voltage.empty:

        print(
            "Minimum current at high voltage:",
            high_voltage["Current(A)"].min()
        )

        print(
            "Maximum current at high voltage:",
            high_voltage["Current(A)"].max()
        )