from app.database.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Boolean
from sqlalchemy.dialects.postgresql import JSONB


class ProductModel(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    brand: Mapped[str] = mapped_column(String(100), nullable=False)

    specs: Mapped[dict] = mapped_column(JSONB, default={}, server_default="{}")

    images: Mapped[list["ProductImageModel"]] = relationship(
        "ProductImageModel", 
        back_populates="product", 
        cascade="all, delete-orphan"
    )

class ProductImageModel(Base):
    __tablename__ = "product_images"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))

    url: Mapped[str] = mapped_column(String(500), nullable=False)
    is_main: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")

    product: Mapped["ProductModel"] = relationship(
        "ProductModel", 
        back_populates="images"
    )