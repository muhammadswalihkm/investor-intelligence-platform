import os
from dotenv import load_dotenv
from vectorstore.azure_ai_search import (
    AzureAISearchVectorStore,
    Retriever
)
from rag.kpi_extractor_rag import (
    retrieve_context,
    build_extraction_prompt
)



load_dotenv()

vector_store = AzureAISearchVectorStore(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    api_key=os.getenv("AZURE_SEARCH_API_KEY"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
)

retriever = Retriever(vector_store.client)



context = retrieve_context(
    retriever=retriever,
    company="apple",
    year=2024
)

prompt = build_extraction_prompt(
    context=context,
    company="apple",
    year=2024
)

print("Prompt length:", len(prompt))
print(prompt[:1000])