
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_model
from sqlalchemy.orm import Session



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins =["http://localhost:3000"],
    allow_methods =["*"]


)

database_model.Base.metadata.create_all(bind= engine)

@app.get("/")
def greet ():
    return "welcome to hexakomb leila"

products = [
    Product(id=1 ,name="phone" ,description="budget phone" ,price=99 ,quantity=10),
    Product(id=2 ,name="laptop" ,description="powerful laptop" ,price=1000 ,quantity=30),
    Product(id=3 ,name="pen" ,description="blue ink pen" ,price=1.99 ,quantity=100),
    Product(id=4 ,name="table" ,description="wooden table" ,price=199.9 ,quantity=20),
    Product(id=5 ,name="bottle" ,description="grey bottle" ,price=209.93 ,quantity=5),
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
    

def init_db():
    db = session()

    count = db.query(database_model.Product).count

    if count ==0:

        for product in products:
            
            db.add(database_model.Product(**product.model_dump()))

        db.commit()
    
init_db()
    

@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products
   

    return products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id ==id).first()
    if db_product:
        return db_product
    return "product not found"

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id ==id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated"
    else:    
        return "no product found"

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id ==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return "product not found"
    
          
        
    