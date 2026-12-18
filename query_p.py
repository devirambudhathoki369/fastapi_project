from fastapi import FastAPI

app = FastAPI()

all_customers = {
    101: {"name": "John Doe", "city": "New York", "risk_profile": "Low"},
    102: {"name": "Jane Smith", "city": "Los Angeles", "risk_profile": "Medium"},
    103: {"name": "Alice Johnson", "city": "Chicago", "risk_profile": "High"},
    104: {"name": "Bob Brown", "city": "Houston", "risk_profile": "Low"}
}

@app.get("/customers")
def get_all_customers(city: str, risk: str):

    filtered_customers = [
        c for c in all_customers.values()
        if c["city"].lower() == city.lower()
        and c["risk_profile"].lower() == risk.lower()
    ]

    return {
        "city": city,
        "risk": risk,
        "customers": filtered_customers,
        "count": len(filtered_customers)
    }