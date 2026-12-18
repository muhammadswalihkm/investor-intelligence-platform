from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
import uuid
from types import SimpleNamespace

class AzureAISearchVectorStore:
    def __init__(
        self,
        endpoint: str,
        api_key: str,
        index_name: str
    ) -> None:

        self.client = SearchClient(
            endpoint=endpoint,
            index_name=index_name,
            credential=AzureKeyCredential(api_key)
        )


    def upload_chunks(
        self,
        chunks,
        embeddings,
        company: str,
        year: str,
        source_file: str
    ) -> None:

        documents = []

        for chunk in chunks:
            vector = embeddings.embed_query(
                chunk.page_content
            )

            documents.append({
                "id": str(uuid.uuid4()),
                "company": company,
                "year": year,
                "source_file": source_file,
                "content": chunk.page_content,
                "content_vector": vector
            })

        result = self.client.upload_documents(documents)
        uploaded = sum(item.succeeded for item in result)
        print(f"Uploaded {uploaded}/{len(documents)} chunks.")

class Retriever:

    def __init__(self, client):
        self.client = client

    def invoke(
        self,
        query: str,
        company: str | None = None,
        year: int | None = None,
        top_k: int = 20
    ):

        filter_expr = None

        if company and year:
            filter_expr = (
                f"company eq '{company}' "
                f"and year eq '{year}'"
            )

        results = self.client.search(
            search_text=query,
            top=top_k,
            filter=filter_expr
        )

        documents = []

        for result in results:
            content = result.get("content", "")
            documents.append(
                SimpleNamespace(page_content=content)
            )

        return documents