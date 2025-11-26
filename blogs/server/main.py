from fastapi import Depends, HTTPException, FastAPI
from models import Products
import uvicorn
from sqlalchemy.orm import Session
from database import Sessions, engine
from fastapi.middleware.cors import CORSMiddleware


import database_models
app = FastAPI()
# CORS for React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = Sessions()
    try:
        yield db
    finally:
        db.close()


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
product = Products(id=5, name="Chair",
                   description="A comfortable chair", price=89.99, quantity=15)

database_models.Base.metadata.create_all(bind=engine)


def init_db():
    db = Sessions()

    existing_count = db.query(database_models.Product).count()
    if existing_count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
        print("Database initialized with sample products.")
    db.close()


init_db()


@app.get("/")
def healthCheck():
    return f'Server is Working on success with localhost 3000'


@app.get("/products/")
def get_all_products(db: Session = Depends(get_db)):
    products = db.query(database_models.Product).all()
    return products


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(
        database_models.Product.id == product_id).first()
    if product:
        return product
    return {"error": "Product not found"}


@app.post("/products/")
def create_product(product: Products, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return {"message": "Product created successfully", "product": product}


@app.put("/products/{product_id}")
def update_product(product_id: int, product: Products, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity
    db.commit()
    db.refresh(db_product)
    return {"message": "Product updated successfully", "product": db_product}


@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
