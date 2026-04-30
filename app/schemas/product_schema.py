from pydantic import BaseModel, ConfigDict, Field
from typing import Any

class ProductBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    brand: str = Field(min_length=1, max_length=100)
    specs: dict[str, Any]

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)