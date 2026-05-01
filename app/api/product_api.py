from fastapi import APIRouter, HTTPException, status, File, UploadFile, Form
from app.database.base import SessionDep
from app.services.product_service import create_product_service, add_image_to_product_service
from app.schemas.product_schema import ProductResponse, ProductCreate, ProductImageCreate, ProductImageResponse, ProductCreateResponse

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
