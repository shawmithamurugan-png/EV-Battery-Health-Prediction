import pandas as pd

data = pd.read_csv(
    "dataset/balanced_splits/test.csv"
)

sample = data.iloc[0]

print("BATTERY TEST SAMPLE")

print("Charge Capacity (Ah):", sample["Charge_Capacity_Ah"])
print("Charge Duration (seconds):", sample["Charge_Duration_s"])
print("Average Voltage (V):", sample["Average_Voltage_V"])
print("Average Current (A):", sample["Average_Current_A"])
print("Average Resistance (Ohm):", sample["Average_Internal_Resistance"])

print("\nACTUAL SOH:", sample["SOH_Percentage"], "%")