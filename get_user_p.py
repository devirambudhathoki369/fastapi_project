from fastapi import FastAPI

app = FastAPI()

all_users = {
    101: {"name": "Ramesh", "salary": 20000, "age": 20},
    102: {"name": "Dipes", "salary": 30000, "age": 15},
    103: {"name": "Harish", "salary": 40000, "age": 20},
    104: {"name": "Abcd", "salary": 250000, "age": 16}
}

@app.get("/users")
def get_users():
    filtered_users = {
        user_id: user
        for user_id, user in all_users.items()
        if user["salary"] > 25000 and user["age"] > 18
    }

    if filtered_users:
        return {"filtered_users": filtered_users}
    else:
        return {"message": "No users found with salary > 25000 and age > 18"}