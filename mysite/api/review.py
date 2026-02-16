from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Review
from mysite.database.schema import ReviewInputSchema, ReviewOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


review_router = APIRouter(prefix='/review', tags=['review'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post('/', response_model=ReviewOutSchema)
async def create_review(review: ReviewInputSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.get('/', response_model=List[ReviewOutSchema])
async def list_review(db: Session = Depends(get_db)):
    return db.query(Review).all()
@review_router.get('/{review_id}', response_model=ReviewOutSchema)
async def detail_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).one_or_none()
    if not review_db:
        raise HTTPException(detail='Review not found', status_code=404)
    return review_db

@review_router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int, user: ReviewInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(Review).filter(Review.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Review not found",status_code=404)

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'Review был успешно изменен!'}

@review_router.delete('/{user_id}', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(Review).filter(Review.id == user_id).first()
    if not user_db:
        raise HTTPException(detail="Review not found",status_code=404)
    db.delete(user_db)
    db.commit()
    return {'message': 'Review был успешно удален!'}