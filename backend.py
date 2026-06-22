from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Product(BaseModel):
    name: str
    price: float

product_db = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Smartphone", "price": 499.99}
]
next_id = 3

@app.get("/products")
def get_products():
    return product_db

@app.post("/products")
def create_product(product: Product):
    global next_id
    new_product = {"id": next_id, "name": product.name, "price": product.price}
    product_db.append(new_product)
    next_id += 1
    return new_product

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product):
    for prod in product_db:
        if prod["id"] == product_id:
            prod["name"] = updated_product.name
            prod["price"] = updated_product.price
            return prod
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    global product_db
    for prod in product_db:
        if prod["id"] == product_id:
            product_db = [p for p in product_db if p["id"] != product_id]
            return {"detail": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")