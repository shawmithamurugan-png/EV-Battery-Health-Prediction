import pandas as pd

data = pd.read_csv(
    "dataset/balanced_splits/test.csv"
)

# Find the test record with the lowest SOH
sample = data.loc[
    data["SOH_Percentage"].idxmin()
]

print("LOW SOH BATTERY SAMPLE")

print("Charge Capacity (Ah):", sample["Charge_Capacity_Ah"])
print("Charge Duration (seconds):", sample["Charge_Duration_s"])
print("Average Voltage (V):", sample["Average_Voltage_V"])
print("Average Current (A):", sample["Average_Current_A"])
print("Average Resistance (Ohm):", sample["Average_Internal_Resistance"])

print("\nACTUAL SOH:", sample["SOH_Percentage"], "%")