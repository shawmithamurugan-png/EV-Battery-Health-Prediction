import pandas as pd
import joblib
import numpy as np
from tensorflow.keras.models import load_model

# Load trained model
model = load_model("battery_soh_ann_balanced.keras")

# Load saved scalers
feature_scaler = joblib.load("battery_scaler_balanced.pkl")
target_scaler = joblib.load("soh_target_scaler.pkl")

# Load one test record
data = pd.read_csv("dataset/balanced_splits/test.csv")

features = [
    "Charge_Capacity_Ah",
    "Charge_Duration_s",
    "Average_Voltage_V",
    "Average_Current_A",
    "Average_Internal_Resistance"
]

# Select one battery record
sample = data[features].iloc[[0]]

actual_soh = data["SOH_Percentage"].iloc[0]

# Scale input
scaled_input = feature_scaler.transform(sample)

# Predict SOH
predicted_scaled = model.predict(
    scaled_input,
    verbose=0
)

predicted_soh = target_scaler.inverse_transform(
    predicted_scaled
)[0][0]

print("ACTUAL SOH:", round(actual_soh, 2), "%")
print("PREDICTED SOH:", round(float(predicted_soh), 2), "%")

print("\nSAVED MODEL TEST SUCCESSFUL!")