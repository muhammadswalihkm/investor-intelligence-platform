import os
from dotenv import load_dotenv
from langchain_core.documents import Document
from llm.azure_openai import get_embeddings
from vectorstore.azure_ai_search import AzureAISearchVectorStore

load_dotenv()

embeddings = get_embeddings()

vector_store = AzureAISearchVectorStore(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    api_key=os.getenv("AZURE_SEARCH_API_KEY"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
)

chunks = [
    Document(page_content="The company reported strong revenue growth."),
    Document(page_content="Supply chain disruption is a major business risk."),
    Document(page_content="The company increased its operating income.")
]

vector_store.upload_chunks(
    chunks=chunks,
    embeddings=embeddings,
    company="sample",
    year="2024",
    source_file="sample.md"
)