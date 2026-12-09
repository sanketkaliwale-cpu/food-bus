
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


@app.get("/health/runtime")
def runtime_health_check():
    """Return safe runtime diagnostics without exposing database credentials."""
    database_url = os.getenv("DATABASE_URL")
    diagnostics = {
        "service": "food-bus-api",
        "psycopg_version": psycopg.__version__,
        "libpq_version": psycopg.pq.version(),
        "database_url_present": bool(database_url),
        "database_url_has_outer_whitespace": (
            bool(database_url) and database_url != database_url.strip()
        ),
        "database_url_has_quote_characters": (
            bool(database_url) and ("'" in database_url or '"' in database_url)
        ),
    }

    if database_url:
        from urllib.parse import urlsplit
        diagnostics["database_url_scheme"] = urlsplit(database_url.strip()).scheme

        try:
            from psycopg.conninfo import conninfo_to_dict

            parsed = conninfo_to_dict(database_url.strip())
            diagnostics["conninfo_parse_ok"] = True
            diagnostics["sslmode"] = parsed.get("sslmode")
            diagnostics["channel_binding"] = parsed.get("channel_binding")
        except Exception:
            # Deliberately avoid returning parser exception text: it may contain secrets.
            diagnostics["conninfo_parse_ok"] = False

    return diagnostics
