from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.models.document import Document
from app.services.qa_service import get_answer
from app.services.vector_service import search_index
from app.config import settings

class QueryRequest(BaseModel):
    query:str
    doc_id: int
    
class QueryResponse(BaseModel):
    answer: str
    sources: list[str]

router = APIRouter()

@router.post("/", response_model=QueryResponse)
def query(request: QueryRequest, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id==request.doc_id).first()
    if not doc:
        raise HTTPException(
            status_code=404,
            detail=f"Document with id {request.doc_id} not found"
        )
    faiss_index_path = doc.faiss_indexes_path
    if not faiss_index_path:
        raise HTTPException(
            status_code=500,
            detail=f"FAISS index for document with id {request.doc_id} not found"
        )
    index_results = search_index(faiss_index_path, request.query, settings.top_k_results)
    answer = get_answer(request.query, index_results)
    return QueryResponse(answer=answer, sources=index_results)