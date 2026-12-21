import pandas as pd

# Read validation results
validation = pd.read_csv(
    "dataset/rechecked_cycle_validation.csv"
)

# Read chronological cycle information
balance = pd.read_csv(
    "dataset/capacity_balance_review.csv"
)

# Select full-cycle candidates
valid = validation[
    validation["Status"] == "Full-cycle candidate"
].copy()

# Add chronological information
valid = valid.merge(
    balance[["File", "Local_Cycle", "Global_Cycle", "Start_Time"]],
    left_on=["File", "Cycle"],
    right_on=["File", "Local_Cycle"],
    how="left"
)

valid = valid.sort_values("Start_Time")

# Calculate initial reference capacity
Q0 = valid.head(5)["Discharge_Capacity_Ah"].median()

# Calculate SOH
valid["SOH_Percentage"] = (
    valid["Discharge_Capacity_Ah"] / Q0
) * 100

# Save separate SOH dataset
valid.to_csv(
    "dataset/cs2_33_validated_soh_candidates.csv",
    index=False
)

print("VALIDATED SOH CANDIDATES:", len(valid))
print("REFERENCE CAPACITY:", Q0, "Ah")

print("\nFIRST 5 SOH VALUES:")
print(valid[[
    "Global_Cycle",
    "Discharge_Capacity_Ah",
    "SOH_Percentage"
]].head())

print("\nSOH DATASET CREATED!")