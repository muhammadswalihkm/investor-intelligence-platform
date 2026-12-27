import os
import time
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

queries = [
    "What was Apple's total net sales in 2024?",
    "How does Apple make money?",
    "What could negatively affect Apple's business?",
    "What was Apple's research and development expenditure?",
    "How dependent is Apple on the iPhone?"
]

for query in queries:

    print("\n" + "=" * 70)
    print("QUESTION:", query)
    print("=" * 70)

    for mode in ["keyword", "vector", "hybrid"]:

        start = time.perf_counter()

        documents = retriever.invoke(
            query=query,
            company="apple",
            year=2024,
            top_k=3,
            search_mode=mode
        )

        elapsed = time.perf_counter() - start

        print(f"\nMODE: {mode.upper()}")
        print(f"Retrieval time: {elapsed:.2f} seconds")

        for i, doc in enumerate(documents, start=1):

            print(f"\nChunk {i}:")
            print(doc.page_content[:1000])