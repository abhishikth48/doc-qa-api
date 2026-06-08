from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
import os, shutil
from app.db.database import get_db
from app.models.document import Document
from app.schemas.document import DocumentDetail, DocumentResponse
from app.services.pdf_service import extract_and_chunk
from app.services.vector_service import create_and_save_index
# from app.services.qa_service import get_answer
from app.config import settings

router = APIRouter()

@router.post("/upload", response_model=DocumentResponse)
def upload_document(file:UploadFile = File(...), db: Session = Depends(get_db)):
    file_loc = os.path.join(settings.upload_dir, file.filename)
    with open(file_loc, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    chunks = extract_and_chunk(file_loc)
    
    doc = Document(filename=file.filename, chunk_count=len(chunks), filepath=file_loc)
    db.add(doc)
    db.flush()
    
    faiss_path = create_and_save_index(chunks,doc.id)
    
    doc.faiss_indexes_path = faiss_path
    db.commit()
    db.refresh(doc)
    return doc
    

@router.get("/", response_model=list[DocumentResponse])
def get_document_list(db: Session = Depends(get_db)):
    return db.query(Document).all()

@router.get("/{doc_id}", response_model=DocumentDetail)
def get_document(doc_id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == doc_id).first()
    if not doc:
        raise HTTPException(
            status_code=404,
            detail=f"Document with id {doc_id} not found"
        )
    return doc

@router.delete("/{doc_id}")
def delete_document(doc_id: int, db: Session = Depends(get_db)):
    doc=db.query(Document).filter(Document.id==doc_id).first()
    if not doc:
        raise HTTPException(
            status_code=404,
            detail=f"Document with id {doc_id} not found"
        )
    shutil.rmtree(doc.faiss_indexes_path, ignore_errors=True)
    os.remove(doc.filepath)
    db.delete(doc)
    db.commit()
    return {"message": f"Document with id {doc_id} deleted successfully"}