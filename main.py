from fastapi import FastAPI, APIRouter
from pydantic import BaseModel
import Orders

app = FastAPI()
router = APIRouter()
app.include_router(Orders.router)


class Customer(BaseModel):
    name: str
    city: str
    age: int
    height: float

# Tijdelijke database
customers = {
    1: Customer(name="Kevin", city="Hoogeveen", age=32, height=1.76),
    2: Customer(name="Martijn", city="Zutphen", age=45, height=1.82),
    3: Customer(name="Jim", city="Utrecht", age=13, height=1.23),
}


# Alle items ophalen
@app.get("/customers")
def get_items():
    return customers


# Eén item ophalen
@app.get("/customers/{item_id}")
def get_item(item_id: int):
    return customers.get(item_id, {"error": "Item not found"})


# Nieuw item toevoegen
@app.post("/customers/{item_id}")
def create_item(item_id: int, item: Customer):
    customers[item_id] = item
    return {"message": "Item added", "item": item}


# Bestaand item aanpassen
@app.put("/customers/{item_id}")
def update_item(item_id: int, item: Customer):
    if item_id not in customers:
        return {"error": "Item not found"}

    customers[item_id] = item
    return {"message": "Item updated", "item": item}


# Item verwijderen
@app.delete("/customers/{item_id}")
def delete_item(item_id: int):
    if item_id not in customers:
        return {"error": "Item not found"}

    del customers[item_id]
    return {"message": "Item deleted"}