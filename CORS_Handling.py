from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

#Allowed Origins(Front-end URL)
origin = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origin, #allowed
    allow_credentials= True,
    allow_methods=["*"], #Get,PUT,POST,DELETE
    allow_headers={"*"}
)

@app.get("/")
def home():
    return{
        "message" : "CORS ENABLE API"
    }


