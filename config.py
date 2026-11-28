import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()
class Config:
    JWT_SECRET_KEY  = os.getenv("JWT_SECRET_KEY")


    SECRET_KEY = os.getenv("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHMEY_DATABASE_MODIFICATIONS = False

    JWT_ACCESS_TOKEN_EXPIRES=timedelta(minutes=int(os.getenv("JWT_ACCESS_TOKEN_EXIPIRES", 15)))
    JWT_REFRESH_TOKEN_EXPIRES=timedelta(days=int(os.getenv("JWT_REFRESH_TOKEN_EXPIRES", 30)))