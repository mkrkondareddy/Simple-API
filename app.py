# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from typing import Optional
import uvicorn

app = FastAPI()

# Pydantic model for request body validation
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

# In-memory "database"
items = {}

# GET endpoint
@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI"}

if __name__="__main__":
