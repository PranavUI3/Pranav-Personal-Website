from fastapi import FastAPI

app = FastAPI(
    title="Pranav AI",
    description="Hybrid Multi-Agent Portfolio Intelligence System",
    version="1.0.0",
)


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