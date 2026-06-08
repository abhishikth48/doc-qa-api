from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from app.config import settings
import os

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def create_and_save_index(chunks: list[str], doc_id: int) -> str:
    # embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = FAISS.from_texts(chunks, embeddings)
    faiss_index_path = os.path.join(settings.faiss_dir, f"{doc_id}_index.faiss")
    vector_store.save_local(faiss_index_path)
    return faiss_index_path

def search_index(index_path: str, query: str, k: int) -> list[str]:
    # embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    faiss_index = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)
    similar_docs = faiss_index.similarity_search(query, k=k)
    return [doc.page_content for doc in similar_docs]