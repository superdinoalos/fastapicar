from fastapi import FastAPI, HTTPException, Depends
from models import Category, Product
from schema import CategorySchema, ProductSchema
from database import SessionLocal
from sqlalchemy.orm import Session
import uvicorn
from typing import List

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

store_app = FastAPI()
@store_app.post('/create/')
async def create_category(category:CategorySchema, db: Session= Depends(get_db)):
    category_db = Category(category_name=category.category_name)
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@store_app.get('/')
async def list_category(db: Session= Depends(get_db)):
    return db.query(Category).all()

@store_app.get('/{category_id}/')
async def detail_category(category_id: int, db: Session= Depends(get_db)):
    category_db = db.query(Category).get(category_id)
    if category_db is None:
        raise HTTPException(status_code=404, detail="Category not found")

    return category_db


@store_app.put('/{category_id}/')
async def update_category(category:CategorySchema,
                          db: Session= Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category.category_id).first()
    if category_db is None:
        raise HTTPException(status_code=404, detail="Category not found")
    db.delete(category_db)
    db.commit()
    return {'message': 'Deleted'}


@store_app.delete('/product/create/', response_model=dict)
async def product_create(product: ProductSchema, db: Session= Depends(get_db)):
    product_db = Product(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return {'massage': 'Saved'}



@store_app.get('/product/')
async def product_list(db: Session= Depends(get_db)):
    return db.query(Product).all()







if __name__ ==  '__main__':
    uvicorn.run(store_app, host='127.0.0.1', port=8000)