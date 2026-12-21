import pandas as pd
import numpy as np
import tensorflow as tf

from pathlib import Path
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Input, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Set random seed
tf.keras.utils.set_random_seed(42)

# Dataset folder
folder = Path("dataset/splits")

# Load scaled datasets
train = pd.read_csv(folder / "train_scaled.csv")
validation = pd.read_csv(folder / "validation_scaled.csv")
test = pd.read_csv(folder / "test_scaled.csv")

# Select five input features
features = [
    "Charge_Capacity_Ah",
    "Charge_Duration_s",
    "Average_Voltage_V",
    "Average_Current_A",
    "Average_Internal_Resistance"
]

target = "SOH_Percentage"

# Separate inputs and outputs
X_train = train[features].to_numpy(dtype=np.float32)
y_train = train[target].to_numpy(dtype=np.float32)

X_val = validation[features].to_numpy(dtype=np.float32)
y_val = validation[target].to_numpy(dtype=np.float32)

X_test = test[features].to_numpy(dtype=np.float32)
y_test = test[target].to_numpy(dtype=np.float32)

# Build ANN model
model = Sequential([
    Input(shape=(5,)),

    Dense(32, activation="relu"),

    Dropout(0.1),

    Dense(16, activation="relu"),

    Dense(1, activation="linear")
])

# Compile model
model.compile(
    optimizer="adam",
    loss="mse",
    metrics=["mae"]
)

# Stop training when validation performance stops improving
early_stop = EarlyStopping(
    monitor="val_loss",
    patience=15,
    restore_best_weights=True
)

# Train model
print("STARTING ANN TRAINING...")

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_val, y_val),
    epochs=200,
    batch_size=32,
    callbacks=[early_stop],
    verbose=1
)

# Save trained model
model.save("battery_soh_ann.keras")

# Test model
predictions = model.predict(X_test).flatten()

# Calculate performance
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

# Display results
print("\nANN TRAINING COMPLETED!")

print("Epochs completed:", len(history.history["loss"]))

print("\nMODEL PERFORMANCE:")
print("MAE:", round(mae, 4))
print("RMSE:", round(rmse, 4))
print("R2 Score:", round(r2, 4))

# Save predictions
results = pd.DataFrame({
    "Actual_SOH": y_test,
    "Predicted_SOH": predictions
})

results.to_csv(
    "dataset/ann_test_predictions.csv",
    index=False
)

print("\nModel saved: battery_soh_ann.keras")
print("Predictions saved: dataset/ann_test_predictions.csv")