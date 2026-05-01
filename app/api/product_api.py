from fastapi import APIRouter, HTTPException, status, File, UploadFile, Form
from app.database.base import SessionDep
from app.services.product_service import (create_product_service, add_image_to_product_service, get_all_product_service,
                                          get_product_by_id)
from app.schemas.product_schema import (ProductResponse, ProductCreate, ProductImageCreate, 
                                        ProductImageResponse, ProductCreateResponse)

product_router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@product_router.post(
        "/", 
        response_model=ProductCreateResponse,
        status_code=status.HTTP_201_CREATED,
        summary="Создать новый товар",
        description="Добавляет устройство в базу данных с гибкими характеристиками (specs)"
        )
async def create_product_api(product_data: ProductCreate, db: SessionDep):
    try:
        new_product = await create_product_service(product_data=product_data, db=db)
        return new_product
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Не удалось создать товар: {str(e)}"
        )

@product_router.get(
        "/all",
        response_model=list[ProductResponse],
        status_code=status.HTTP_200_OK,
        summary="Получить все продукты",
        description="Получает всю информацию о всех продуктах"
)
async def get_all_products_api(db: SessionDep):
    products = await get_all_product_service(db=db)
    return products

@product_router.get(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK,
    summary="Получить продукт по ID",
    description="Получает информацию по указанному ID продукцию"
)
async def get_product_by_id_api(db: SessionDep, product_id: int):
    product = await get_product_by_id(product_id=product_id, db=db)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product is not found")
    return product
    
@product_router.post(
        "/{product_id}/images/",
        response_model=ProductImageResponse,
        status_code=status.HTTP_201_CREATED,
        summary="Добавить картинку к продукту",
        description="Добавляет картинку к введеному ID продукту"
        )
async def add_image_to_product_api(db: SessionDep, product_id: int, file: UploadFile = File(...), is_main: bool = Form(False)):
    try:
        new_image = await add_image_to_product_service(
            product_id=product_id,
            file=file,
            is_main=is_main,
            db=db
        )

        if not new_image:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Товар с ID {product_id} не найден"
            )
        
        return new_image
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Не удалось сохранить изображение: {str(e)}"
        )
