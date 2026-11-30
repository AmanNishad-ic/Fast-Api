from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import Settings


app = FastAPI()
origin = Settings.origin
# #Allowed Origins(Front-end URL)
# origin = os.getenv("origin")
# DB_URL = os.getenv("DB_URL")
# SECRET_KEY = os.getenv("SECRET_KEY")
#  ORIGIN = ["http://localhost:5173"]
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


