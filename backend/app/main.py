from fastapi import FastAPI

from backend.app.core.config import settings
from backend.app.api.patients import router as patients_router
from backend.app.api.documents import router as documents_router


app = FastAPI(
    title=settings.APP_NAME,
    description="Clinical Document Intelligence and Decision Support API",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


app.include_router(
    patients_router,
    prefix=settings.API_V1_PREFIX
)

app.include_router(
    documents_router,
    prefix=settings.API_V1_PREFIX
)


@app.get("/", tags=["General"])
def root() -> dict[str, str]:
    return {
        "message": "Welcome to MediCore-AI API",
        "status": "running"
    }


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION
    }