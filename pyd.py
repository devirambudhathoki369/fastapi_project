from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class LoanApplication(BaseModel):
    applicant_name: str
    applicant_age: int
    loan_amount: float
    applicant_income: float
    loan_term_years: int
    interest_rate: float


@app.post("/predict")
def predict_loan(application: LoanApplication):

    approved = (
        application.applicant_income > 3000 and
        application.loan_term_years > 2 and
        application.interest_rate > 3
    )

    return {
        "applicant name": application.applicant_name,
        "Loan amount": application.loan_amount,
        "Interest Rate": application.interest_rate,
        "message": "Your loan has been approved" if approved else "Your loan has been rejected"
    }
    

