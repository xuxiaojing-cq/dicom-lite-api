from fastapi import APIRouter

from src.app.api.v1 import health, instances, series, studies

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(studies.router, prefix="/api/v1")
api_router.include_router(series.router, prefix="/api/v1")
api_router.include_router(instances.router, prefix="/api/v1")
