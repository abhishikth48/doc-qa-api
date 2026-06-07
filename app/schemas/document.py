from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DocumentResponse(BaseModel):
    id: int
    filename: str
    chunk_count: int
    created_at: datetime

    model_config = {"from_attributes": True}

class DocumentDetail(DocumentResponse):
    filepath: str
    faiss_index_path: Optional[str] = None
    updated_at: Optional[datetime] = None