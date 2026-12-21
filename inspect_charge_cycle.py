import pandas as pd

file_path = "dataset/CS2_33_8_30_10.xlsx"

data = pd.read_excel(
    file_path,
    sheet_name="Channel_1-006"
)

for cycle_no in [22, 23, 24]:

    cycle = data[
        data["Cycle_Index"] == cycle_no
    ]

    print("\nCYCLE:", cycle_no)

    result = cycle.groupby("Step_Index").agg(
        Rows=("Data_Point", "count"),
        Current_Min=("Current(A)", "min"),
        Current_Max=("Current(A)", "max"),
        Voltage_Min=("Voltage(V)", "min"),
        Voltage_Max=("Voltage(V)", "max"),
        Charge_Min=("Charge_Capacity(Ah)", "min"),
        Charge_Max=("Charge_Capacity(Ah)", "max")
    )

    print(result)