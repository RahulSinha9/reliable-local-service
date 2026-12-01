from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI(
    title="Reliable Local Service",
    description="A simple containerized HTTP service",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "service": "reliable-local-service",
        "status": "running",
        "message": "Welcome to Reliable Local Service",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
