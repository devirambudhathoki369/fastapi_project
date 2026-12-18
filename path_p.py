from fastapi import FastAPI


app = FastAPI()

customer_ris_profiles = {
    101: {"name": "John Doe", "risk_profile": "Low"},
    102: {"name": "Jane Smith", "risk_profile": "Medium"},
    103: {"name": "Alice Johnson", "risk_profile": "High"}
}

@app.get("/customer/{customer_id}")
def get_customer_ris_profile(customer_id: int):
    if customer_id not in customer_ris_profiles:
        return {"error": "Customer not found"}

    profile = customer_ris_profiles[customer_id]
    return {
        "customer_id": customer_id,
        "name": profile["name"],
        "risk_profile": profile["risk_profile"]
    }



@app.get("/model/{model_name}/customer/{customer_id}")
def get_model_prediction(model_name: str, customer_id: int):
    return {
        "model_name": model_name,
        "customer_id": customer_id,
        "prediction": "Approved" 
    }


@app.get("/customers")
def get_all_customers(city: str, risk: str):
    return {
        "city": city,
        "risk": risk
    }