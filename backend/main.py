"""Food Bus API entry point.

This is the initial FastAPI scaffold. Database, authentication, and business
routes will be added in later steps.
"""

from fastapi import FastAPI

app = FastAPI(
    title="Food Bus API",
    description="Backend API for the Food Bus customer, admin, and delivery apps.",
    version="0.1.0",
)


@app.get("/", tags=["General"])
def root():
    return {
        "message": "Welcome to the Food Bus API",
        "status": "starting",
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Basic health check; does not yet check database connectivity."""
    return {
        "status": "ok",
        "service": "food-bus-api",
    }
