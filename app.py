
import numpy as np
import joblib

from flask import Flask, render_template, request
from tensorflow.keras.models import load_model

app = Flask(__name__)

# =========================================
# LOAD TRAINED ANN MODEL AND SCALERS
# =========================================

model = load_model("battery_soh_ann_balanced.keras")

feature_scaler = joblib.load("battery_scaler_balanced.pkl")

target_scaler = joblib.load("soh_target_scaler.pkl")


# =========================================
# HOME PAGE
# =========================================

@app.route("/")
def home():
    return render_template("home.html")


# =========================================
# ABOUT PAGE
# =========================================

@app.route("/about")
def about():
    return render_template("about.html")


# =========================================
# HOW IT WORKS PAGE
# =========================================

@app.route("/how-it-works")
def how_it_works():
    return render_template("how_it_works.html")


# =========================================
# PREDICTION PAGE
# =========================================

@app.route("/predict-page")
def predict_page():
    return render_template(
        "index.html",
        prediction=None,
        error=None
    )


# =========================================
# BATTERY SOH PREDICTION
# =========================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Read the five battery measurements
        capacity = float(request.form["capacity"])
        duration = float(request.form["duration"])
        voltage = float(request.form["voltage"])
        current = float(request.form["current"])
        resistance = float(request.form["resistance"])

        # Keep the same feature order used during training
        values = [
            capacity,
            duration,
            voltage,
            current,
            resistance
        ]

        # Validate measurements
        if not all(np.isfinite(values)) or any(v <= 0 for v in values):
            raise ValueError("Invalid measurements")

        # Convert input to NumPy array
        input_data = np.array(
            [values],
            dtype=np.float32
        )

        # Scale input measurements
        scaled_input = feature_scaler.transform(input_data)

        # Predict using trained ANN
        scaled_prediction = model.predict(
            scaled_input,
            verbose=0
        )

        # Convert prediction back to SOH percentage
        prediction = target_scaler.inverse_transform(
            scaled_prediction
        )[0][0]

        # Validate prediction
        if not np.isfinite(prediction):
            raise ValueError("Invalid prediction")

        # Display prediction
        return render_template(
            "index.html",
            prediction=round(float(prediction), 2),
            error=None
        )

    except (ValueError, KeyError):

        return render_template(
            "index.html",
            prediction=None,
            error="Please enter valid positive battery measurements."
        )

    except Exception:

        app.logger.exception("Battery SOH prediction failed")

        return render_template(
            "index.html",
            prediction=None,
            error="Prediction could not be completed. Please try again."
        ), 500


# =========================================
# RUN FLASK APPLICATION
# =========================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
@app.route("/")
def home():
    return render_template("home.html")