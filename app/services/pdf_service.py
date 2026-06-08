import fitz
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import settings

def extract_and_chunk(file_path: str) -> list[str]:
    doc = fitz.open(file_path)
    final_text = ""
    for page in doc:
        final_text += page.get_text()
    splitter = RecursiveCharacterTextSplitter(chunk_size=settings.chunk_size, chunk_overlap=settings.chunk_overlap)
    return splitter.split_text(final_text)