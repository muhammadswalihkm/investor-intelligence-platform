import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from llm.azure_openai import get_openai_client
from vectorstore.azure_ai_search import (
    AzureAISearchVectorStore,
    Retriever
)

router = APIRouter()


class ChatRequest(BaseModel):
    question: str
    company: str
    year: int


@router.post("/chat")
def chat(request: ChatRequest):

    vector_store = AzureAISearchVectorStore(
        endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
        api_key=os.getenv("AZURE_SEARCH_API_KEY"),
        index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
    )

    retriever = Retriever(vector_store.client)

    documents = retriever.invoke(
        query=request.question,
        company=request.company,
        year=request.year,
        top_k=5
    )

    if not documents:
        raise HTTPException(
            status_code=404,
            detail="No relevant documents found"
        )

    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    prompt = f"""
    Company: {request.company}
    Year: {request.year}

    Context:
    {context}

    Question:
    {request.question}

    Answer using only the provided context.
    If the context is insufficient, say so.
    """

    client = get_openai_client()

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT"),
        messages=[
            {
                "role": "system",
                "content": "You are an expert financial analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "answer": response.choices[0].message.content
    }