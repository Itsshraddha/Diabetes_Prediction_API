
import pandas as pd
import joblib

# Load the trained machine learning model
model = joblib.load("model/model.pkl")

MODEL_VERSION = "1.0.0"

def predict_diabetes(data):

    # Convert input data into a DataFrame
    input_data = pd.DataFrame([{
        "gender": data.gender,
        "age": data.age,
        "hypertension": data.hypertension,
        "heart_disease": data.heart_disease,
        "smoking_history": data.smoking_history,
        "bmi": data.bmi,
        "HbA1c_level": data.HbA1c_level,
        "blood_glucose_level": data.blood_glucose_level
    }])

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Generate result
    result = "Diabetes Detected" if prediction == 1 else "No Diabetes Detected"

    return {
        "prediction": int(prediction),
        "result": result,
        "calculated_bmi": data.bmi
    }
