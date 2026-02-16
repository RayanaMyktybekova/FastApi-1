from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageInputSchema, ProductImageOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


product_image_router = APIRouter(prefix='/product-image', tags=['product-image'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_image_router.post('/', response_model=ProductImageOutSchema)
async def create_product_image(image: ProductImageInputSchema, db: Session = Depends(get_db)):
    image_db = ProductImage(**image.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db

@product_image_router.get('/', response_model=List[ProductImageOutSchema])
async def list_product_images(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()
@product_image_router.get('/{image_id}', response_model=ProductImageOutSchema)
async def detail_product_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(ProductImage).filter(ProductImage.id == image_id).one_or_none()
    if not image_db:
        raise HTTPException(detail='Image not found', status_code=404)
    return image_db

@product_image_router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int, user: ProductImageInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(ProductImage).filter(ProductImage.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Product_image not found",status_code=404)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'Product_image был успешно изменен!'}

@product_image_router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(ProductImage).filter(ProductImage.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Product_image not found",status_code=404)
    db.delete(user_db)
    db.commit()
    return {'message': 'Product_image был успешно удален!'}