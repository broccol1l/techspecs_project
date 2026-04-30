from fastapi import APIRouter, HTTPException, status
from app.database.base import SessionDep
from app.services.product_service import create_product_service
from app.schemas.product_schema import ProductResponse, ProductCreate

product = APIRouter()


@product.post(
        "/products", 
        response_model=ProductResponse,
        status_code=status.HTTP_201_CREATED,
        summary="Создать новый товар",
        description="Добавляет устройство в базу данных с гибкими характеристиками (specs)"
        )
async def create_product_api(product_data: ProductCreate, db: SessionDep):
    try:
        new_product = create_product_service(product_data=product_data, db=db)
        return new_product
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Не удалось создать товар: {str(e)}"
        )
