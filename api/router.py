from .routes import manifest_router

from fastapi import APIRouter

router = APIRouter()

router.include_router(manifest_router, prefix="/api/v1", tags=["manifest"])
