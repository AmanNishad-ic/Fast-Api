from fastapi import FastAPI
import json

app = FastAPI()


@app.get("/")
def greet():
    return {"hello": "Aman, welcome to FastAPI"}


@app.get("/hello")
def hello():
    return {"message": "This is hello page"}


@app.get("/student")
def student():
    with open("data.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    return data