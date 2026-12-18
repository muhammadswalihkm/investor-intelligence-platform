import os
from dotenv import load_dotenv
from vectorstore.azure_ai_search import AzureAISearchVectorStore

load_dotenv()

vector_store = AzureAISearchVectorStore(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    api_key=os.getenv("AZURE_SEARCH_API_KEY"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
)

count = vector_store.client.get_document_count()

print("Number of documents:", count)