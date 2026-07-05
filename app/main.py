from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="HELIX Memory Service",
    version="0.0.1",
    description="Local-first external memory lookup service for HELIX Memory Service v0.",
)

app.include_router(router)
