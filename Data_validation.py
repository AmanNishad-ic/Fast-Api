from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class User(BaseModel):
    name: str
    age: int
    email : str
@app.post("/creat_user")
def creat_user(user:User):
    return{
        "message" : "User Created",
        "data": user
    }