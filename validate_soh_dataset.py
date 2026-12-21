import pandas as pd

data = pd.read_csv(
    "dataset/cs2_33_validated_soh_candidates.csv"
)

data["SOH_Percentage"] = pd.to_numeric(
    data["SOH_Percentage"],
    errors="coerce"
)

print("TOTAL RECORDS:", len(data))

print("\nMISSING SOH VALUES:")
print(data["SOH_Percentage"].isnull().sum())

print("\nDUPLICATE CYCLE IDs:")
print(data["Global_Cycle"].duplicated().sum())

print("\nSOH STATISTICS:")
print(data["SOH_Percentage"].describe())

print("\nSOH BELOW OR EQUAL TO 100%:")
print((data["SOH_Percentage"] <= 100).sum())

print("\nSOH ABOVE 100%:")
print((data["SOH_Percentage"] > 100).sum())