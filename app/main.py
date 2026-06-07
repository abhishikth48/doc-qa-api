from fastapi import FastAPI
from app.db.database import engine, Base

from app.config import settings
# print("DB URL: ", settings.database_url)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="doc-qa-api",
    description="q/a assistant",
    version="1.0"
)

@app.get("/health")
def health_check():
    return {"status" : "ok"}