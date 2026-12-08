
import os
import logging

import psycopg
from fastapi import FastAPI
from fastapi.responses import JSONResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("Installed Psycopg version: %s", psycopg.__version__)
app = FastAPI(
    title="Food Bus API",
    description="Backend API for the Food Bus customer, admin, and delivery apps.",
    version="0.2.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to the Food Bus API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "food-bus-api",
    }


@app.get("/health/db")
def database_health_check():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": "DATABASE_URL environment variable is missing",
            },
        )

    try:
        with psycopg.connect(
            database_url,
            connect_timeout=10,
        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()

        if result and result[0] == 1:
            return {
                "status": "ok",
                "database": "connected",
            }

        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "message": "Database query returned an unexpected result",
            },
        )

    except Exception:
        logger.exception("Neon database connection test failed")
        return JSONResponse(
            status_code=503,
            content={
                "status": "error",
                "message": "Database connection failed. Check Render logs.",
            },
        )

    
        


