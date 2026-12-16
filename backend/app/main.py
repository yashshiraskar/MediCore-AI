
from fastapi import FastAPI

app = FastAPI(
    title="MediCore-AI",
    description="Clinical Document Intelligence and Decision Support API",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to MediCore-AI API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "MediCore-AI",
        "version": "0.1.0"
    }