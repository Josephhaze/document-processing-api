from fastapi import FastAPI
from api.router import router

app = FastAPI(
    title="Document Processing API",
    description= """
    Backend API for processing and populating PDF forms using applicant data
    from multiple sources. Built with hexagonal architecture to keep domain
    logic isolated from infrastructure concerns.
    """,
    version="1.0",
)

app.include_router(router)