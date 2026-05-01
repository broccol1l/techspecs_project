from fastapi import FastAPI
from app.api.product_api import product_router

app = FastAPI(
    title="TechSpecs API",
    description="Единая база данных технических характеристик современных гаджетов и электроники",
    version="1.0.0"
)

app.include_router(product_router)

@app.get("/", tags=["Root"])
async def root():
    return {
        "project": "TechSpecs",
        "status": "online",
        "message": "Добро пожаловать в API технических спецификаций"
    }
