from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated

# Pydantic model for validating user input
class UserInput(BaseModel):

    gender: Literal["Female", "Male", "Other"]

    age: Annotated[int, Field(gt=0, lt=120)]

    weight: Annotated[float, Field(gt=0, description="Weight in kg")]

    height: Annotated[float, Field(gt=0, lt=2.5, description="Height in meters")]

    hypertension: Literal[0, 1]

    heart_disease: Literal[0, 1]

    smoking_history: Literal[
        "never",
        "No Info",
        "current",
        "former",
        "ever",
        "not current"
    ]

    HbA1c_level: Annotated[float, Field(gt=0)]

    blood_glucose_level: Annotated[int, Field(gt=0)]


    # Calculate BMI automatically
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)


# Request Model: Defines what data the client must send to your API.
# Response Model: Defines what data your API will send back to the client.

# Response Model
class PredictionResponse(BaseModel):
    prediction: int
    result: str
    calculated_bmi: float