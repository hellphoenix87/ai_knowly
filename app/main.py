from fastapi import FastAPI
from app.routes import ingest

app = FastAPI(title="AI Knowly")


app.include_router(ingest.router, prefix="/ingest", tags=["ingest"])
