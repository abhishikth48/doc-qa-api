from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.config import settings

def get_answer(query: str, context_chunks: list[str]) -> str:
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that answers questions based in the provided context."),
        ("user", "Context:\n{context}\n\nQuestion:\n{question}\n\nAnswer:")
    ])
    
    # llm = ChatGroq(model="llama3-8b-8192", api_key=settings.groq_api_key)
    llm = ChatGroq(model="llama-3.1-8b-instant", api_key=settings.groq_api_key)
    
    chain = prompt | llm | StrOutputParser()
    context = "\n\n".join(context_chunks)
    
    return chain.invoke({"context": context, "question": query})
