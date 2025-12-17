
from fastapi import FastAPI
from models import Product


app = FastAPI()

products =[
    Product(id=1,name="phone",description="budget phone",price=99,quantity=10),
    Product(id=2,name="Laptop",description="budget laptop",price=999,quantity=5),
    Product(id=3,name="Tablet",description="budget tablet",price=499,quantity=7),
    Product(id=4,name="Monitor",description="budget monitor",price=199,quantity=3),
    Product(id=5,name="Pen",description="budget pen",price=49,quantity=7)
]

@app.get("/")
def home_page():
    return {"message": "Welcome to the Product API"}

@app.get("/products")
def get_all_products():
    return products

@app.get("/products/{id}")
def get_product(id:int):
    for product in products:
        if product.id == id:
            return product
    return {"message : product not found"}

@app.post("/products")
def create_product(product:Product):
    products.append(product)
    return product

@app.put("/products")
def updating_product(id:int, updated_product:Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = updated_product
            return "updated_product successfully"
        
    return {"message : Product not found"}

@app.delete("/products")
def delete_product(product:Product):
    for i in range( len(products)):
        if products[i].id == product.id:
            del products[i]
            return {"message":"product deleted successfully","delegit ted_product": product}
    return {"message : product not found"}