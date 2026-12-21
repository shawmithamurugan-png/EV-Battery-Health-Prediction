import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib
from pathlib import Path

folder = Path("dataset/balanced_splits")

# Load datasets
train = pd.read_csv(folder / "train.csv")
validation = pd.read_csv(folder / "validation.csv")
test = pd.read_csv(folder / "test.csv")

# Select five input features
features = [
    "Charge_Capacity_Ah",
    "Charge_Duration_s",
    "Average_Voltage_V",
    "Average_Current_A",
    "Average_Internal_Resistance"
]

# Separate inputs
X_train = train[features]
X_val = validation[features]
X_test = test[features]

# Fit scaler using training data only
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

# Save scaled data with SOH target
for name, X, original in [
    ("train_scaled.csv", X_train_scaled, train),
    ("validation_scaled.csv", X_val_scaled, validation),
    ("test_scaled.csv", X_test_scaled, test)
]:
    output = pd.DataFrame(X, columns=features)
    output["SOH_Percentage"] = original["SOH_Percentage"].values
    output.to_csv(folder / name, index=False)

# Save a separate scaler
joblib.dump(scaler, "battery_scaler_balanced.pkl")

print("BALANCED DATA SCALING COMPLETED!")
print("Training:", X_train_scaled.shape)
print("Validation:", X_val_scaled.shape)
print("Testing:", X_test_scaled.shape)
print("Scaler saved successfully!")