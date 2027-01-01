from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.rag.embedding_service import get_embedding_model
from app.rag.vector_store import close_connection_pool


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load embedding model during application startup
    print("Loading embedding model...")

    get_embedding_model()

    print("Embedding model loaded successfully!")

    yield

    close_connection_pool()
    print("Pranav AI is shutting down...")


app = FastAPI(
    title="Pranav AI",
    description="Hybrid Multi-Agent Portfolio Intelligence System",
    version="1.0.0",
    lifespan=lifespan,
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