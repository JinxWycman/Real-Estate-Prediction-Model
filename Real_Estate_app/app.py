from flask import Flask, render_template, request
import numpy as np
import pickle
import os

app = Flask(__name__)

# Load the trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "real_estate_model.pkl")

try:
    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)
except FileNotFoundError:
    raise RuntimeError(f"❌ Model file not found at: {MODEL_PATH}")
except Exception as e:
    raise RuntimeError(f"❌ Failed to load model: {str(e)}")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Collect input values from form
        transaction_date = float(request.form["transaction_date"])
        house_age = float(request.form["house_age"])
        distance_to_mrt = float(request.form["distance_to_mrt"])
        num_stores = int(request.form["num_convenience_stores"])
        latitude = float(request.form["latitude"])
        longitude = float(request.form["longitude"])

        # Arrange features for prediction
        input_features = np.array([[transaction_date, house_age, distance_to_mrt,
                                    num_stores, latitude, longitude]])

        # Make prediction
        prediction = model.predict(input_features)[0]
        result = f"🏡 Estimated Price: {prediction:.2f} per unit area"

    except ValueError:
        result = "⚠ Please enter valid numeric values."
    except Exception as e:
        result = f"❌ An error occurred: {str(e)}"

    return render_template("index.html", prediction_text=result)


if __name__ == "__main__":
    app.run(debug=True)