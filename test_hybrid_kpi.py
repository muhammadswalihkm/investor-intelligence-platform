import os
from dotenv import load_dotenv

from vectorstore.azure_ai_search import (
    AzureAISearchVectorStore,
    Retriever
)

from rag.kpi_extractor_rag import extract_financial_metrics

load_dotenv()

vector_store = AzureAISearchVectorStore(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    api_key=os.getenv("AZURE_SEARCH_API_KEY"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
)

retriever = Retriever(vector_store.client)

metrics = extract_financial_metrics(
    retriever=retriever,
    company="apple",
    year=2024
)

print(metrics.model_dump_json(indent=2))