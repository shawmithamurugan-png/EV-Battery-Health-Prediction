import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib
from pathlib import Path

# Load training, validation and testing datasets
folder = Path("dataset/splits")

train = pd.read_csv(folder / "train.csv")
validation = pd.read_csv(folder / "validation.csv")
test = pd.read_csv(folder / "test.csv")

# Select input features
features = [
    "Charge_Capacity_Ah",
    "Charge_Duration_s",
    "Average_Voltage_V",
    "Average_Current_A",
    "Average_Internal_Resistance"
]

target = "SOH_Percentage"

# Separate inputs and target
X_train = train[features]
X_val = validation[features]
X_test = test[features]

# Create scaler
scaler = StandardScaler()

# Fit only on training data
X_train_scaled = scaler.fit_transform(X_train)

# Transform validation and testing data
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

# Save scaled datasets
pd.DataFrame(X_train_scaled, columns=features).assign(
    SOH_Percentage=train[target].values
).to_csv(folder / "train_scaled.csv", index=False)

pd.DataFrame(X_val_scaled, columns=features).assign(
    SOH_Percentage=validation[target].values
).to_csv(folder / "validation_scaled.csv", index=False)

pd.DataFrame(X_test_scaled, columns=features).assign(
    SOH_Percentage=test[target].values
).to_csv(folder / "test_scaled.csv", index=False)

# Save scaler for future website integration
joblib.dump(scaler, "battery_scaler.pkl")

print("FEATURE SCALING COMPLETED!")

print("Training shape:", X_train_scaled.shape)
print("Validation shape:", X_val_scaled.shape)
print("Testing shape:", X_test_scaled.shape)

print("\nScaler saved as battery_scaler.pkl")