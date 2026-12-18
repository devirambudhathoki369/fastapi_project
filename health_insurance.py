from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class HealthInsuranceApplication(BaseModel):
    applicant_name: str
    applicant_age: int
    applicant_income: float
    pre_existing_conditions: bool
    bmi: float
    smoking_status: bool

class Config:
    min_age = 18
    max_age = 65
    min_income = 10000
    max_income = 200000
    min_bmi = 18.5
    max_bmi = 30.0


@app.post("/predict_health_insurance")
def predict_health_insurance(application: HealthInsuranceApplication):
    eligible = (
        application.applicant_age >= 20 and
        application.applicant_income >= 20000 and
        application.bmi >= 18.5 and
        application.bmi <= 30.0 and
        not application.smoking_status
    )

    return {
        "applicant name": application.applicant_name,
        "applicant age": application.applicant_age,
        "applicant income": application.applicant_income,
        "pre-existing conditions": application.pre_existing_conditions,
        "BMI": application.bmi,
        "smoking status": application.smoking_status,
        "message": "You are eligible for health insurance" if eligible else "You are not eligible for health insurance"
    }