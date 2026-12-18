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
    query="total net sales revenue",
    company="apple",
    year=2024,
    top_k=3
)


context = "\n\n".join(
    doc.page_content for doc in documents
)

question = "What was Apple's total revenue in 2024?"

prompt = f"""
Answer the question using the provided context.

Context:
{context}

Question:
{question}
"""

print(prompt)

# print("Context length:", len(context))
# print(context[:1000])
