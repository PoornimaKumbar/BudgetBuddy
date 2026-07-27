from fastapi import FastAPI
from app.database import engine

app = FastAPI(title="BudgetBuddy API")

@app.get("/")
def home():
    return {
        "message": "BudgetBuddy is running!"
    }

@app.get("/db")
def check_database():
    try:
        connection = engine.connect()
        connection.close()
        return {"message": "PostgreSQL Connected Successfully!"}
    except Exception as e:
        return {"error": str(e)}