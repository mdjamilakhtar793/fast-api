from fastapi import FastAPI
from models import Products
import uvicorn

app = FastAPI()

products = [
    Products(id=1, name="Phone", description="A smartphone",
             price=699.99, quantity=50),
    Products(id=2, name="Laptop", description="A powerful laptop",
             price=999.99, quantity=30),
    Products(id=3, name="Pen", description="A blue ink pen",
             price=1.99, quantity=100),
    Products(id=4, name="Table", description="A wooden table",
             price=199.99, quantity=20),
]


@app.get("/")
def healthCheck():
    return f'Server is Working on success with localhost 3000'


@app.get("/products/")
def get_all_products():
    return products


@app.get("/products/{id}")
def get_Products_By_Id(id: int):
    for product in products:
        if product.id == id:
            return product
    return "Products is not Founds"


@app.post("/new-products")
def addProducts(product: Products):
    products.append(product)
    return product


@app.put("/product")
def update_Product(id: int, product: Products):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product is Added Successfully"
    return "Products is Not Found"


@app.delete("/delete")
def delete_Product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product is Deleted Success"
    return "Product is Not Found... Please try one more times"


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
