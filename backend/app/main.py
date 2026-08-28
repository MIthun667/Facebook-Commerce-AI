from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.core.config import settings
from app.core.redis import close_redis, redis_client
from app.db.session import engine
from app.modules.auth.router import router as auth_router
from app.modules.ai.router import router as ai_router
from app.modules.products.router import router as commerce_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

    await close_redis()
    await engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-native commerce operating system for Facebook businesses",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(ai_router)
app.include_router(commerce_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.FRONTEND_URL,
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
async def health():
    database_status = "unavailable"
    redis_status = "unavailable"

    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))
        database_status = "healthy"
    except Exception:
        database_status = "unhealthy"

    try:
        pong = await redis_client.ping()
        if pong:
            redis_status = "healthy"
    except Exception:
        redis_status = "unhealthy"

    overall_status = (
        "healthy"
        if database_status == "healthy" and redis_status == "healthy"
        else "degraded"
    )

    return {
        "status": overall_status,
        "services": {
            "api": "healthy",
            "database": database_status,
            "redis": redis_status,
        },
    }
