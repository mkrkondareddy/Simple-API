from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn

app = FastAPI()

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

# POST endpoint to create an item
@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    if item_id in items:
        raise HTTPException(status_code=400, detail="Item already exists")
    items[item_id] = item
    return items[item_id]

# PUT endpoint to update an existing item
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    # Update item completely; for partial updates use PATCH or customize logic
    items[item_id] = item
    return items[item_id]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, debug=True)

