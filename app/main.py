from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.db import Base, engine

# Import models so SQLAlchemy can create tables
from app.database import models

from app.routers import (
    summarize,
    translate,
    email,
    history,
)

from app.core.config import settings
from app.core.logging_config import logger


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Second Brain REST API built with FastAPI"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(summarize.router)
app.include_router(translate.router)
app.include_router(email.router)
app.include_router(history.router)


@app.get("/")
def root():
    logger.info("Root endpoint accessed")

    return {
        "message": "Welcome to Second Brain API",
        "version": settings.APP_VERSION
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }