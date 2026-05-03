from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import Product
from database import session,engine
from sqlalchemy.orm import Session
import database_models

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)
database_models.Base.metadata.create_all(bind=engine)

@app.get('/')
async def greet():
    return 'Hi User'

products=[
    Product(id=1,name='Laptop',description='This is a brand new product',price=12.6,quantity=2),
    Product(id=2,name='Phone',description='This is a brand new product',price=12.6,quantity=2),
    Product(id=5,name='Computer',description='This is a brand new product',price=12.6,quantity=2)
]

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=session()
    count=db.query(database_models.Product).count
    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()

init_db()

@app.get('/products')
async def get_all_products(db:Session=Depends(get_db)):
    db_products= db.query(database_models.Product).all()
    return db_products

@app.get('/products/{id}')
async def get_product_by_id(id:int, db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product
    else:
        return 'product not found'

@app.post('/products')
async def add_product(product:Product,db:Session=Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put('/products/{id}')
async def update_product_by_id(id:int, product:Product, db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return 'product updated'
    else:
        return 'no product found'

@app.delete('/products/{id}')
async def delete_product(id:int, db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return 'product deleted successfully'
    else:
        return ' product not found'