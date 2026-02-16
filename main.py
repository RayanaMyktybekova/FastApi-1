import uvicorn
from fastapi import FastAPI
from mysite.database.db import engine, Base
from mysite.api import user, category, subcategory, product, product_image, review, auth
from mysite.admin.setup import setup_admin

Base.metadata.create_all(bind=engine)

shop_app = FastAPI()

shop_app.include_router(user.user_router)
shop_app.include_router(category.category_router)
shop_app.include_router(subcategory.subcategory_router)
shop_app.include_router(product.product_router)
shop_app.include_router(product_image.product_image_router)
shop_app.include_router(review.review_router)
setup_admin(shop_app)

shop_app.include_router(auth.auth_router)

if __name__ == '__main__':
    uvicorn.run(shop_app, host="127.0.0.1", port=8001)