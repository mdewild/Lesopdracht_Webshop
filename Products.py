from pydantic import BaseModel
from fastapi import APIRouter


class Product(BaseModel):
    product: str
    price: float
    number: int
    discount: bool

# Tijdelijke database
products = {
    1: Product(product="GTAVI", price=100.00, number=1, discount=False),
    2: Product(product="tandenborstel", price=3.22, number=3, discount=True),
    3: Product(product="Jas", price=234.00, number=1, discount=True),
}

router = APIRouter()

# Alle items ophalen
@router.get("/products")
async def get_items():
    return products


# Eén item ophalen
@router.get("/products/{item_id}")
async def get_item(item_id: int):
    return products.get(item_id, {"error": "Item not found"})


# Nieuw item toevoegen
@router.post("/products/{item_id}")
async def create_item(item_id: int, item: Product):
    products[item_id] = item
    return {"message": "Item added", "item": item}


# Bestaand item aanpassen
@router.put("/products/{item_id}")
async def update_item(item_id: int, item: Product):
    if item_id not in Product:
        return {"error": "Item not found"}

    products[item_id] = item
    return {"message": "Item updated", "item": item}


# Item verwijderen
@router.delete("/products/{item_id}")
async def delete_item(item_id: int):
    if item_id not in products:
        return {"error": "Item not found"}

    del products[item_id]
    return {"message": "Item deleted"}

