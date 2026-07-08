from schemas import ProductUpdateRequest
from sqlalchemy.orm import Session
from models import *


def update_product_service(product_id: int, product_update: ProductUpdateRequest, db: Session):
    find_product_db = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if not find_product_db:
        return None

    find_product_db.name = product_update.name
    find_product_db.price = product_update.price

    db.commit()
    db.refresh(find_product_db)

    return find_product_db
