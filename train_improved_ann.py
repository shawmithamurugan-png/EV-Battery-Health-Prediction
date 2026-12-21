import pandas as pd
import numpy as np
import tensorflow as tf
import joblib

from pathlib import Path
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Input, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping

from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

tf.keras.utils.set_random_seed(42)

# Load balanced datasets
folder = Path("dataset/balanced_splits")

train = pd.read_csv(folder / "train_scaled.csv")
validation = pd.read_csv(folder / "validation_scaled.csv")
test = pd.read_csv(folder / "test_scaled.csv")

# Input features
features = [
    "Charge_Capacity_Ah",
    "Charge_Duration_s",
    "Average_Voltage_V",
    "Average_Current_A",
    "Average_Internal_Resistance"
]

# Separate X and Y
X_train = train[features].values
X_val = validation[features].values
X_test = test[features].values

y_train = train["SOH_Percentage"].values.reshape(-1, 1)
y_val = validation["SOH_Percentage"].values.reshape(-1, 1)
y_test = test["SOH_Percentage"].values.reshape(-1, 1)

# Scale target using training data only
y_scaler = StandardScaler()

y_train_scaled = y_scaler.fit_transform(y_train)
y_val_scaled = y_scaler.transform(y_val)

joblib.dump(y_scaler, "soh_target_scaler.pkl")

# Build improved ANN
model = Sequential([
    Input(shape=(5,)),
    Dense(32, activation="relu"),
    Dropout(0.1),
    Dense(16, activation="relu"),
    Dense(1, activation="linear")
])

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
    loss="mse",
    metrics=["mae"]
)

# Stop when validation performance stops improving
early_stop = EarlyStopping(
    monitor="val_loss",
    patience=20,
    restore_best_weights=True
)

# Train
print("TRAINING IMPROVED ANN MODEL...")

history = model.fit(
    X_train,
    y_train_scaled,
    validation_data=(X_val, y_val_scaled),
    epochs=300,
    batch_size=32,
    callbacks=[early_stop],
    verbose=1
)

# Predict test data
pred_scaled = model.predict(X_test)

# Convert predictions back to SOH percentages
predictions = y_scaler.inverse_transform(
    pred_scaled
).flatten()

# Evaluate
mae = mean_absolute_error(y_test.flatten(), predictions)

rmse = np.sqrt(
    mean_squared_error(y_test.flatten(), predictions)
)

r2 = r2_score(y_test.flatten(), predictions)

# Baseline: predict training mean for every test record
baseline = np.full(
    len(y_test),
    y_train.mean()
)

baseline_mae = mean_absolute_error(
    y_test.flatten(),
    baseline
)

# Save model
model.save("battery_soh_ann_balanced.keras")

# Save predictions
results = pd.DataFrame({
    "Actual_SOH": y_test.flatten(),
    "Predicted_SOH": predictions
})

results.to_csv(
    "dataset/ann_balanced_test_predictions.csv",
    index=False
)

print("\nIMPROVED ANN TRAINING COMPLETED!")
print("Epochs:", len(history.history["loss"]))

print("\nMODEL PERFORMANCE:")
print("MAE:", round(mae, 4))
print("RMSE:", round(rmse, 4))
print("R2:", round(r2, 4))

print("\nBASELINE MAE:", round(baseline_mae, 4))

print("\nModel saved: battery_soh_ann_balanced.keras")
print("Target scaler saved: soh_target_scaler.pkl")