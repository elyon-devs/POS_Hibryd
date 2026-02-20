import os
from dotenv import load_dotenv

load_dotenv()

Config = dict(
    DB_HOST=os.getenv("DB_HOST"),
    DB_USER=os.getenv("DB_USER"),
    DB_PASSWORD=os.getenv("DB_PASSWORD"),
    DB_NAME=os.getenv("DB_NAME"),
    DB_PORT=os.getenv("DB_PORT"),
    PORT=os.getenv("PORT"),
    JWT_SECRET=os.getenv("JWT_SECRET"),
    JWT_EXPIRES_IN=os.getenv("JWT_EXPIRES_IN"),
    JWT_REFRESH_EXPIRES=os.getenv("JWT_REFRESH_EXPIRES"),
)
