
import os
import asyncpg

from dotenv import load_dotenv
from fastapi import Request

load_dotenv()


async def create_db_pool():
    """Create PostgreSQL connection pool."""

    return await asyncpg.create_pool(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        min_size=1,
        max_size=5
    )


async def get_db_pool(request: Request):
    """Get database connection pool from application state."""

    return request.app.state.db_pool
