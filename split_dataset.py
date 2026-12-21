import pandas as pd
from pathlib import Path

# Load model feature dataset
data = pd.read_csv(
    "dataset/model_features.csv"
)

# Arrange records chronologically
data = data.sort_values(
    "Global_Cycle"
).reset_index(drop=True)

# Calculate split sizes
total = len(data)

train_end = int(total * 0.70)
val_end = train_end + int(total * 0.15)

# Split without shuffling
train_data = data.iloc[:train_end]
val_data = data.iloc[train_end:val_end]
test_data = data.iloc[val_end:]

# Create output folder
output_folder = Path("dataset/splits")
output_folder.mkdir(parents=True, exist_ok=True)

# Save datasets
train_data.to_csv(
    output_folder / "train.csv", index=False
)

val_data.to_csv(
    output_folder / "validation.csv", index=False
)

test_data.to_csv(
    output_folder / "test.csv", index=False
)

# Display results
print("DATASET SPLITTING COMPLETED!")

print("\nTraining records:", len(train_data))
print("Validation records:", len(val_data))
print("Testing records:", len(test_data))

print("\nSaved files:")
print("dataset/splits/train.csv")
print("dataset/splits/validation.csv")
print("dataset/splits/test.csv")