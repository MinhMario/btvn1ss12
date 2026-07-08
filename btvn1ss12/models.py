# Chứa tất cả các bảng trong DATABASE
import database
from sqlalchemy import Column, Integer, String, Float


class ProductModel(database.Base):
    # Tên bảng trong database
    __tablename__ = "products"

    # Các thuộc tính, cột của bảng

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String(50), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)
