import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split

# Read feature dataset
data = pd.read_csv("dataset/model_features.csv")

# Divide SOH into 10 groups
data["SOH_Band"] = pd.qcut(
    data["SOH_Percentage"],
    q=10,
    labels=False,
    duplicates="drop"
)

# First split: 70% training, 30% remaining
train, remaining = train_test_split(
    data,
    test_size=0.30,
    random_state=42,
    stratify=data["SOH_Band"]
)

# Second split: 15% validation, 15% testing
validation, test = train_test_split(
    remaining,
    test_size=0.50,
    random_state=42,
    stratify=remaining["SOH_Band"]
)

# Remove helper column
for df in [train, validation, test]:
    df.drop(columns=["SOH_Band"], inplace=True)

# Create new folder
folder = Path("dataset/balanced_splits")
folder.mkdir(parents=True, exist_ok=True)

# Save files
train.to_csv(folder / "train.csv", index=False)
validation.to_csv(folder / "validation.csv", index=False)
test.to_csv(folder / "test.csv", index=False)

# Display results
for name, df in [
    ("TRAIN", train),
    ("VALIDATION", validation),
    ("TEST", test)
]:
    print("\n", name)
    print("Records:", len(df))
    print(df["SOH_Percentage"].describe())

print("\nBALANCED DATA SPLITS CREATED!")