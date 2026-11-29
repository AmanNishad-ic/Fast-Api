from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
users = []
class User(BaseModel):
    name : str
    age : int

@app.post("/users")
def create_user(user:User):
    users.append(user)
    return {
        "massage":"User Created",
        "data" : user
    }

@app.put("/users/{user_id}")
def updated_user(user_id:int,user:User,notify:bool = False):
    if user_id < len(users):
        users[user_id] = user

        return {
            "massage" : "User Updated",
            "notify" : notify,
            "Data" : user
        }
    return {"error" : "user not found"}

@app.get("/users")
def get_user():
    return users
