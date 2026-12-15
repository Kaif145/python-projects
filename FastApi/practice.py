from fastapi import FastAPI
from module import Products

app = FastAPI()
product = [
    Products(id=1, name = "phone", description = "A smartphone", price= 699.99, quantity =30),
    Products(id=2, name = "phone", description = "A iPhone", price= 6555.99, quantity =3550),
]

@app.get("/allproduct")
def get_all_product():
    return product
@app.post("/add")
def add_product(new_product: Products):
    product.append(new_product)
    print("product added successfully")
    return new_product

@app.get("/product/{id}")
def product_id(id: int):
    for itme in product:
        if itme.id == id:
            return itme
    return "Producet not found"
