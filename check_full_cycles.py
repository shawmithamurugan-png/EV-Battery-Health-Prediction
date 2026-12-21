import pandas as pd
from pathlib import Path

folder = Path("dataset")
files = list(folder.glob("*.xlsx"))

all_records = []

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

        current = cycle["Current(A)"]
        voltage = cycle["Voltage(V)"]

        # Constant-current charging
        cc_charge = (
            current.between(0.45, 0.65) &
            (voltage < 4.20)
        )

        # Constant-voltage charging
        cv_charge = (
            (voltage >= 4.19) &
            (current > 0.05) &
            (current < 0.55)
        )

        # Charging termination measurement
        cv_end = (
            (voltage >= 4.19) &
            (current > 0) &
            (current <= 0.05)
        )

        # Discharging
        discharge = cycle[current < -0.1]

        if discharge.empty:
            min_voltage = None
            discharge_capacity = None
            reaches_cutoff = False

        else:
            min_voltage = discharge["Voltage(V)"].min()

            discharge_capacity = (
                discharge["Discharge_Capacity(Ah)"].max()
                - discharge["Discharge_Capacity(Ah)"].min()
            )

            reaches_cutoff = min_voltage <= 2.8

        has_cc = cc_charge.any()
        has_cv = cv_charge.any()
        has_cv_end = cv_end.any()

        if discharge.empty:
            status = "No discharge"

        elif not reaches_cutoff:
            status = "Partial discharge"

        elif has_cc and has_cv and has_cv_end:
            status = "Full-cycle candidate"

        else:
            status = "Needs review"

        all_records.append({
            "Source_File": file.name,
            "Local_Cycle": cycle_no,
            "Start_Time": cycle["Date_Time"].min(),
            "CC_Rows": int(cc_charge.sum()),
            "CV_Rows": int(cv_charge.sum()),
            "CV_End_Rows": int(cv_end.sum()),
            "Discharge_Rows": len(discharge),
            "Discharge_Capacity_Ah": discharge_capacity,
            "Minimum_Discharge_Voltage": min_voltage,
            "Status": status
        })

result = pd.DataFrame(all_records)

result = result.sort_values("Start_Time").reset_index(drop=True)

result.insert(0, "Record_ID", range(1, len(result) + 1))

result.to_csv(
    folder / "full_cycle_validation.csv",
    index=False
)

print("TOTAL RECORDS:", len(result))

print("\nVALIDATION RESULTS:")
print(result["Status"].value_counts())

print("\nFIRST 10 RECORDS:")
print(result.head(10).to_string(index=False))

print("\nVALIDATION FILE SAVED!")