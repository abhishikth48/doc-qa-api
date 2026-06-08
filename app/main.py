from fastapi import FastAPI
from app.db.database import engine, Base

from app.config import settings
from app.api.endpoints import documents
from app.api.endpoints import query
from app.models.document import Document
import os
os.makedirs(settings.upload_dir, exist_ok=True)
os.makedirs(settings.faiss_dir, exist_ok=True)
# print("DB URL: ", settings.database_url)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="doc-qa-api",
    description="q/a assistant",
    version="1.0"
)

app.include_router(
    documents.router,
    prefix="/documents",
    tags=["documents"]
)

app.include_router(
    query.router,
    prefix="/query",
    tags=["query"]
)

@app.get("/health")
def health_check():
    return {"status" : "ok"}