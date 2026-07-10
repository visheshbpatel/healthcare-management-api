from fastapi import FastAPI

from app.api.routers import patients

app = FastAPI(
    title="Healthcare Management API",
    description="A Rest API for managing healthcare data, patients, and related resources.",
    version="1.0.0"
)

app.include_router(patients.router)


@app.get("/")
def root():
    return {
        "message":"Healthcare Management API is running successfully."
    }

