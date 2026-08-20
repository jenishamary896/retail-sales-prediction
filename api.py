from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

# Load model + encoders
model = joblib.load("sales_prediction_model.pkl")
encoders = joblib.load("encoders.pkl")

@app.get("/")
def home():
    return {"message": "Sales Prediction API is running"}

@app.post("/predict")
def predict(data: dict):

    try:
        input_data = [
            data["Postal Code"],
            encoders["Category"].transform([data["Category"]])[0],
            encoders["Region"].transform([data["Region"]])[0],
            encoders["Segment"].transform([data["Segment"]])[0],
            encoders["Ship Mode"].transform([data["Ship Mode"]])[0],
            encoders["Sub-Category"].transform([data["Sub-Category"]])[0],
            encoders["State"].transform([data["State"]])[0]
        ]

        prediction = model.predict([input_data])
        return {"predicted_sales": float(prediction[0])}

    except Exception as e:
        return {"error": str(e)}