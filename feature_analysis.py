import pandas as pd

data = pd.read_csv(
    "dataset/model_features.csv"
)

print("DATASET SHAPE:")
print(data.shape)

print("\nDATA TYPES:")
print(data.dtypes)

print("\nFEATURE STATISTICS:")
print(data.describe().round(3).T)

print("\nCORRELATION WITH SOH:")
correlation = data.corr(numeric_only=True)

print(
    correlation["SOH_Percentage"]
    .sort_values(ascending=False)
    .round(3)
)

print("\nDUPLICATE RECORDS:")
print(data.duplicated().sum())