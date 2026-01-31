from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine

# Create FastAPI app FIRST
app = FastAPI(title="AI Study Planner API")

# Root test route
@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}

# Database test route
@app.get("/db-test")
def test_db():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        return {"db_response": [row[0] for row in result]}
