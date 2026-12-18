
import pymysql
import os
from dotenv import load_dotenv
from pathlib import Path

# Locate and load .env file
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

def get_connection():

    conn = pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor
    )

    return conn
def get_db():
    conn=get_connection()
    try:
        yield conn
    finally:
        conn.close()
