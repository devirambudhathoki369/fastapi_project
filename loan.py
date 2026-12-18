from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class LoanApplication(BaseModel):
    age: int
    salary: float
    loan_amount: float
    employement_years: int


@app.post("/predict")
def predict_loan(application: LoanApplication):
    if application.salary > 50000 and application.employement_years > 2:
        decision = "Approved"
    else:
        decision = "Rejected"
    return {"decision": decision}

@app.get("/customer/{customer_id}")
def get_customer(customer_id: int):
    return {
        "customer_id": customer_id
    }