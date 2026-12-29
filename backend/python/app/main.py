
from fastapi import FastAPI
from app.api.chat import router as chat_router

app = FastAPI(
    title="Pranav AI",
    description="Hybrid Multi-Agent Portfolio Intelligence System",
    version="1.0.0",
)

app.include_router(chat_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "success": True,
        "message": "Welcome to Pranav AI!",
    }


@app.get("/health")
async def health_check():
    return {
        "success": True,
        "service": "Pranav AI",
        "status": "healthy",
    }
