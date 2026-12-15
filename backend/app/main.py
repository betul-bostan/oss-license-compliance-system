from fastapi import FastAPI

from app.presentation.health import router as health_router

app = FastAPI(title="OSS License Compliance System")
app.include_router(health_router)
