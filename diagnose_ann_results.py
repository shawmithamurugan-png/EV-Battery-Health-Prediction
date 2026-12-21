import pandas as pd

folder = "dataset/splits/"

# Check SOH distribution
for name in ["train", "validation", "test"]:

    data = pd.read_csv(folder + name + ".csv")

    print("\n", name.upper(), "DATASET")
    print(data["SOH_Percentage"].describe())

# Check actual and predicted SOH
predictions = pd.read_csv(
    "dataset/ann_test_predictions.csv"
)

print("\nACTUAL TEST SOH:")
print(predictions["Actual_SOH"].describe())

print("\nPREDICTED TEST SOH:")
print(predictions["Predicted_SOH"].describe())

print("\nFIRST 10 COMPARISONS:")
print(predictions.head(10).round(2))