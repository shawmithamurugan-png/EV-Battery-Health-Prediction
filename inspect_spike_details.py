import pandas as pd

file_path = "dataset/CS2_33_8_30_10.xlsx"

data = pd.read_excel(
    file_path,
    sheet_name="Channel_1-006"
)

for cycle_no in [22, 23, 24]:

    cycle = data[
        data["Cycle_Index"] == cycle_no
    ].sort_values("Data_Point")

    discharge = cycle[
        cycle["Current(A)"] < -0.1
    ]

    print("\nCYCLE:", cycle_no)
    print("Total rows:", len(cycle))
    print("Discharge rows:", len(discharge))

    if not discharge.empty:

        capacity = (
            discharge["Discharge_Capacity(Ah)"].max()
            - discharge["Discharge_Capacity(Ah)"].min()
        )

        print("Discharge capacity:", capacity)

        print("Minimum voltage:",
              discharge["Voltage(V)"].min())

        print("Maximum voltage:",
              discharge["Voltage(V)"].max())

        print("\nStep details:")

        print(
            discharge.groupby("Step_Index").agg(
                Rows=("Data_Point", "count"),
                Min_Voltage=("Voltage(V)", "min"),
                Max_Voltage=("Voltage(V)", "max"),
                Min_Capacity=("Discharge_Capacity(Ah)", "min"),
                Max_Capacity=("Discharge_Capacity(Ah)", "max")
            )
        )