
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request

from api.database import create_db_pool
from api.routes import sales, analytics


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db_pool = await create_db_pool()
    print("PostgreSQL connection pool created")

    try:
        yield
    finally:
        await app.state.db_pool.close()
        print("PostgreSQL connection pool closed")


app = FastAPI(
    title="Retail Sales Analytics API",
    description="REST API for Retail Sales ETL Analytics",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(sales.router)
app.include_router(analytics.router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Retail Sales Analytics API",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check(request: Request):
    try:
        async with request.app.state.db_pool.acquire() as connection:
            await connection.fetchval("SELECT 1")

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
