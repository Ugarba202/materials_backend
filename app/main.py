from fastapi import FastAPI
from app.database.db import engine
from app.database.base import Base

app = FastAPI(title="Materials App Backend")

# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Materials API is running"}
