import pandas as pd

# Read combined cycle dataset
file_path = "dataset/cs2_33_cycle_summary_review.csv"

data = pd.read_csv(file_path)

# Arrange records by date
data["Start_Time"] = pd.to_datetime(data["Start_Time"])

data = data.sort_values("Start_Time").reset_index(drop=True)

# Select complete discharge candidates
valid = data[
    data["Status"] == "Complete candidate"
].copy()

# Calculate reference capacity using first 5 candidates
Q0 = valid.head(5)["Discharge_Capacity_Ah"].median()

# Calculate SOH
data["SOH_Percentage"] = None

data.loc[valid.index, "SOH_Percentage"] = (
    data.loc[valid.index, "Discharge_Capacity_Ah"] / Q0
) * 100

# Save new dataset
data.to_csv(
    "dataset/cs2_33_soh_review.csv",
    index=False
)

print("REFERENCE CAPACITY:", Q0, "Ah")

print("\nFIRST 10 SOH RECORDS:")
print(
    data[["Global_Cycle", "Discharge_Capacity_Ah", "SOH_Percentage"]]
    .head(10)
)

print("\nLAST 10 SOH RECORDS:")
print(
    data[["Global_Cycle", "Discharge_Capacity_Ah", "SOH_Percentage"]]
    .tail(10)
)

print("\nSOH DATASET SAVED SUCCESSFULLY!")