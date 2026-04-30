from app.schemas.product_schema import ProductCreate
from app.models.product import ProductModel
from sqlalchemy.ext.asyncio import AsyncSession


async def create_product_service(product_data: ProductCreate, db: AsyncSession):
    add_prod_db = ProductModel(**product_data.model_dump())
    db.add(add_prod_db)
    await db.commit()
    await db.refresh(add_prod_db)

    return add_prod_db