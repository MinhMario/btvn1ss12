from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, engine
from models import *
from sqlalchemy.orm import Session
from database import *
from schemas import *
from productservice import *

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Chạy dự án thành công"}


# Code API để cập nhật thông tin sản phẩm
@app.put("/products/{product_id}", response_model=UpdateProductResponse, status_code=status.HTTP_200_OK)
def handle_update_product(product_id: int, product_update: ProductUpdateRequest, db: Session = Depends(get_database)):
    updated_product_db = update_product_service(product_id=product_id, product_update=product_update, db=db)
    if not updated_product_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Khong tim thay san pham")
    return {
        'message': 'Product updated successfully',
        'data': updated_product_db
    }
