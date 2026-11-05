from fastapi import FastAPI
from module import Products

app = FastAPI()

product = [
    Products(id=1, name = "phone", description = "A smartphone", price= 699.99, quantity =30),
    Products(id=2, name = "phone", description = "A iPhone", price= 6555.99, quantity =3550),
]


@app.post("/add")
def add_product(new_product:Products):
    product.append(new_product)
    print("product add susscesfully")
    return new_product

@app.get("/product")
def get_product():
    return product

@app.get("/")
def greet():
    return "hey maxi"


@app.put("/update/{product_id}")
def update_product(product_id:int, update_product:Products):
    for index, item in enumerate(product):
        if(item.id == product_id):
            product[index] = update_product
            return update_product
    return {"Message": "Product not found"}


@app.delete("/delete/{product_id}")
def delete_product(product_id:int):
    for index, item in enumerate(product):
         if(item.id == product_id):
            product.remove(product[index]) 
    return {"Message": "Product is deleteded"}

# ok this called FastApi 


