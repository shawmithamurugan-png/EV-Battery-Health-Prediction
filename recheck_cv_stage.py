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

    for cycle_no, cycle in data.groupby("Cycle_Index"):

        current = cycle["Current(A)"]
        voltage = cycle["Voltage(V)"]

        # Constant-current charging
        cc = (
            (current >= 0.45) &
            (voltage < 4.199)
        )

        # Actual CV current taper
        cv = (
            (voltage >= 4.199) &
            (current > 0.05) &
            (current < 0.50)
        )

        # CV termination
        cv_end = (
            (voltage >= 4.199) &
            (current > 0) &
            (current <= 0.05)
        )

        # Discharge measurements
        discharge = cycle[current < -0.1]

        discharge_capacity = None
        minimum_voltage = None

        if not discharge.empty:
            discharge_capacity = (
                discharge["Discharge_Capacity(Ah)"].max()
                - discharge["Discharge_Capacity(Ah)"].min()
            )

            minimum_voltage = discharge["Voltage(V)"].min()

        if discharge.empty:
            status = "No discharge"

        elif minimum_voltage > 2.8:
            status = "Partial discharge"

        elif cc.any() and cv.any() and cv_end.any():
            status = "Full-cycle candidate"

        else:
            status = "Needs review"

        records.append({
            "File": file.name,
            "Cycle": cycle_no,
            "CC_Rows": int(cc.sum()),
            "CV_Rows": int(cv.sum()),
            "CV_End_Rows": int(cv_end.sum()),
            "Discharge_Capacity_Ah": discharge_capacity,
            "Status": status
        })

result = pd.DataFrame(records)

result.to_csv(
    folder / "rechecked_cycle_validation.csv",
    index=False
)

print("TOTAL RECORDS:", len(result))

print("\nCORRECTED VALIDATION:")
print(result["Status"].value_counts())

print("\nSAVED: rechecked_cycle_validation.csv")