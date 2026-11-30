import os
from dotenv import load_dotenv

load_dotenv()

class Settings():
    origin = os.getenv("origin")
    DB_URL = os.getenv("DB_URL")
    SECRET_KEY = os.getenv("SECRET_KEY")
Setting = Settings()