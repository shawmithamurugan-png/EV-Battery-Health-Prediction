import pandas as pd

files_to_check = {
    "CS2_33_10_04_10.xlsx": 23,
    "CS2_33_10_05_10.xlsx": 7,
    "CS2_33_11_01_10.xlsx": 25
}

for file, cycle_number in files_to_check.items():

    data = pd.read_excel(
        "dataset/" + file,
        sheet_name="Channel_1-006"
    )

    cycle = data[data["Cycle_Index"] == cycle_number]

    print("\nFILE:", file)
    print("CYCLE:", cycle_number)

    result = cycle.groupby("Step_Index").agg(
        Rows=("Data_Point", "count"),
        Current_Min=("Current(A)", "min"),
        Current_Max=("Current(A)", "max"),
        Voltage_Min=("Voltage(V)", "min"),
        Voltage_Max=("Voltage(V)", "max"),
        Capacity_Min=("Discharge_Capacity(Ah)", "min"),
        Capacity_Max=("Discharge_Capacity(Ah)", "max")
    )

    print(result)