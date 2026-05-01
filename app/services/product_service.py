import os
import uuid
from fastapi import UploadFile
from app.schemas.product_schema import ProductCreate, ProductImageCreate
from app.models.product import ProductModel, ProductImageModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from sqlalchemy import select

UPLOAD_DIR = "app/static/uploads"

async def create_product_service(product_data: ProductCreate, db: AsyncSession):
    add_prod_db = ProductModel(**product_data.model_dump())
    db.add(add_prod_db)
    await db.commit()
    await db.refresh(add_prod_db)

    return add_prod_db

async def get_all_product_service(db: AsyncSession):
    query = select(ProductModel).options(selectinload(ProductModel.images))
    result = await db.execute(query)
    return result.scalars().all()

async def get_product_by_id(product_id: int, db: AsyncSession):
    query = select(ProductModel).where(ProductModel.id==product_id).options(selectinload(ProductModel.images))
    result = await db.execute(query)
    return result.scalar_one_or_none()
    

async def add_image_to_product_service(
        product_id: int,
        file: UploadFile,
        is_main: bool,
        db: AsyncSession
        ):
    product = await db.get(ProductModel, product_id)
    if not product:
        return None
    
    if not file.filename:
        raise Exception("Файл не имеет имени")
    
    file_extension = os.path.splitext(file.filename)[1].lower()
    unique_filename = f"{uuid.uuid4()}{file_extension}"

    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    db_url = f"static/uploads/{unique_filename}"

    try:
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)
    except Exception as e:
        raise Exception(f"Ошибка при записи файла на диск: {e}")
    
    new_image = ProductImageModel(
        url=db_url,
        is_main=is_main,
        product_id=product_id
    )

    db.add(new_image)
    await db.commit()
    await db.refresh(new_image)

    return new_image