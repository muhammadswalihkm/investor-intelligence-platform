import os
from dotenv import load_dotenv
from vectorstore.azure_ai_search import (
    AzureAISearchVectorStore,
    Retriever
)

load_dotenv()

vector_store = AzureAISearchVectorStore(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    api_key=os.getenv("AZURE_SEARCH_API_KEY"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
)

retriever = Retriever(vector_store.client)

documents = retriever.invoke(
    query="total revenue net income financial statements",
    company="tesla",
    year=2024,
    top_k=5
)

print("Retrieved chunks:", len(documents))

for i, doc in enumerate(documents):
    print(f"\nChunk {i + 1}:")
    print(doc.page_content[:1000])