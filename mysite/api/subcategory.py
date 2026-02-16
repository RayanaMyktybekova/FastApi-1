from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import SubCategory
from mysite.database.schema import SubCategoryInputSchema, SubCategoryOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategory_router = APIRouter(prefix='/subcategory', tags=['subcategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@subcategory_router.post('/', response_model=SubCategoryOutSchema)
async def create_subcategory(subcategory: SubCategoryInputSchema, db: Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())
    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db

@subcategory_router.get('/', response_model=List[SubCategoryOutSchema])
async def list_subcategory(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()

@subcategory_router.get('/{subcategory_id}', response_model=SubCategoryOutSchema)
async def detail_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).one_or_none()
    if not subcategory_db:
        raise HTTPException(detail='Subcategory not found', status_code=404)
    return subcategory_db

@subcategory_router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int, user: SubCategoryInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(SubCategory).filter(SubCategory.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Subcategory not found",status_code=404)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'Subcategory был успешно изменен!'}

@subcategory_router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(SubCategory).filter(SubCategory.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Subcategory not found",status_code=404)
    db.delete(user_db)
    db.commit()
    return {'message': 'Subcategory был успешно удален!'}