from pydantic import BaseModel
from fastapi import APIRouter


class Order(BaseModel):
    product: str
    price: float
    number: int
    discount: bool

# Tijdelijke database
orders = {
    1: Order(product="GTAVI", price=100.00, number=1, discount=False),
    2: Order(product="tandenborstel", price=3.22, number=3, discount=True),
    3: Order(product="Jas", price=234.00, number=1, discount=True),
}

router = APIRouter()

# Alle items ophalen
@router.get("/orders")
async def get_items():
    return orders


# Eén item ophalen
@router.get("/orders/{item_id}")
async def get_item(item_id: int):
    return orders.get(item_id, {"error": "Item not found"})


# Nieuw item toevoegen
@router.post("/orders/{item_id}")
async def create_item(item_id: int, item: Order):
    orders[item_id] = item
    return {"message": "Item added", "item": item}


# Bestaand item aanpassen
@router.put("/orders/{item_id}")
async def update_item(item_id: int, item: Order):
    if item_id not in Order:
        return {"error": "Item not found"}

    orders[item_id] = item
    return {"message": "Item updated", "item": item}


# Item verwijderen
@router.delete("/orders/{item_id}")
async def delete_item(item_id: int):
    if item_id not in orders:
        return {"error": "Item not found"}

    del orders[item_id]
    return {"message": "Item deleted"}

