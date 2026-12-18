from fastapi import FastAPI

app = FastAPI()

class UserApplication:
	username: str
	salary: float
	age: int
	

all_users={
	101: {"name": "Ramesh", "salary":20000, "age":20},
	102: {"name": "Dipes", "salary":30000, "age":15},
	103: {"name": "Harish", "salary":40000, "age":20},
	104: {"name": "Abcd", "salary":250000, "age":16}
}

@app.get("/users")
def get_users():
	return {"message" : "This page is for returning the users" }
	
	
@app.post("/create/users")
def se_users(application: UserApplication):
	if application.age>18:
		return {"message" : "user accepted"}
	else:
		return {"message" : "you can't register"}
	
	

@app.get("/users/{user_id}")
def get_user(user_id: int):
	if user_id in all_users:
		return all_users[user_id]
	else:
		return {"message" : "user not found"}

