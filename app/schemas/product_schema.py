from pydantic import BaseModel, ConfigDict, Field
from typing import Any

class ProductBase(BaseModel):
    name: str = Field(
        min_length=1, 
        max_length=255,
        description="Полное название устройства", 
        examples=["Iphone 17 Pro Max"]
        )
    brand: str = Field(
        min_length=1, 
        max_length=100,
        description="Полное название бренда",
        examples=["Apple"]
        )
    specs: dict[str, Any] = Field(
        default={},
        description="JSON с техническими характеристиками",
        examples=[{"cpu": "A19 Bionic", "ram": "12GB", "screen": "OLED"}]
    )

class ProductCreate(ProductBase):
    pass

class ProductImageBase(BaseModel):
    url: str = Field(description="Ссылка на изображение")
    is_main: bool = Field(default=False, description="Сделать обложкой")

class ProductImageCreate(ProductImageBase):
    pass

class ProductImageResponse(ProductImageBase):
    id: int
    product_id: int

    model_config = ConfigDict(from_attributes=True)

class ProductCreateResponse(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class ProductResponse(ProductBase):
    id: int
    images: list[ProductImageResponse] = []

    model_config = ConfigDict(from_attributes=True)
    