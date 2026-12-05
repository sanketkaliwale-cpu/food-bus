from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os
import psycopg

app = FastAPI(
    title="Food Bus API",
    description="Backend API for Food Bus",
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
            content={"status": "error", "message": "DATABASE_URL is missing"},
        )

    try:
        with psycopg.connect(database_url, connect_timeout=10) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

        return {"status": "ok", "database": "connected"}

   except Exception:
    logging.exception("Database connection failed")
    return JSONResponse(
        status_code=503,
        content={"status": "error", "message": "Database connection failed"},
    )
        

