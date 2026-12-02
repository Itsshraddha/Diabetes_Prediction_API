from fastapi import FastAPI,HTTPException
from model.prediction import predict_diabetes,model,MODEL_VERSION
from schema.pydantic import UserInput, PredictionResponse
# Load the trained machine learning model

app = FastAPI(title="Diabetes Prediction API")


# Home route
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Diabetes Prediction API"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "version": MODEL_VERSION,
        "model_loaded": model is not None
    }


# Prediction route
@app.post("/predict",response_model=PredictionResponse)
def model_predict(data: UserInput):

    try:
        # Call prediction function
        result = predict_diabetes(data)

        return result

    except Exception as e:

        # Handle unexpected errors
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )
