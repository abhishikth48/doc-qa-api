from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.config import settings

def get_answer(query: str, context_chunks: list[str]) -> str:
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
    You are a document question-answering assistant.

    Use ONLY the information provided in the context.
    - Do not use any knowledge outside the provided context.
    - Treat the context as the only source of truth.

    Rules:
    - Answer strictly from the context.
    - Answer ONLY using information present in the context.
    - Do not make up information.
    - If the answer is not present in the context, say:
    "I could not find this information in the document."
    - Cite the chunk numbers used in your answer, for example: [Chunk 1], [Chunk 3].
    - Keep answers concise and factual.
    """
        ),
        (
            "user",
            """
    Context:
    {context}

    Question:
    {question}
    """
        )
    ])
    
    if not context_chunks:
        return "I could not find relevant information in the document."
    
    # llm = ChatGroq(model="llama3-8b-8192", api_key=settings.groq_api_key)
    llm = ChatGroq(model="llama-3.1-8b-instant", api_key=settings.groq_api_key, temperature=0)
    
    chain = prompt | llm | StrOutputParser()
    context = "\n\n".join(
        [f"[Chunk {i+1}]\n{chunk}"
        for i, chunk in enumerate(context_chunks)]
    )
    
    return chain.invoke({"context": context, "question": query})
