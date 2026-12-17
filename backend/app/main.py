
from fastapi import FastAPI

# Initialize FastAPI application
app = FastAPI(
    title="MediCore-AI",
    description="Clinical Document Intelligence and Decision Support API",
    version="0.1.0"
)


# Root endpoint
@app.get("/", tags=["General"])
def root() -> dict[str, str]:
    return {
        "message": "Welcome to MediCore-AI API",
        "status": "running"
    }


# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "application": "MediCore-AI",
        "version": "0.1.0"
    }
