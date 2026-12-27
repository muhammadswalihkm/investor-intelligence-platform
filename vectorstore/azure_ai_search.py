from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
import uuid
import time
from types import SimpleNamespace

from azure.search.documents.models import VectorizedQuery
from llm.azure_openai import get_embeddings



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

        batch_size = 20

        for start in range(0, len(chunks), batch_size):

            batch = chunks[start:start + batch_size]

            texts = [
                chunk.page_content for chunk in batch
            ]

            vectors = embeddings.embed_documents(texts)

            if len(vectors) != len(batch):
                raise RuntimeError("Embedding count mismatch")

            documents = []

            for chunk, vector in zip(batch, vectors):

                documents.append({
                    "id": str(uuid.uuid4()),
                    "company": company,
                    "year": str(year),
                    "source_file": source_file,
                    "content": chunk.page_content,
                    "content_vector": vector
                })

            result = self.client.upload_documents(documents)

            uploaded = sum(
                item.succeeded for item in result
            )

            print(
                f"Uploaded {uploaded}/{len(documents)} chunks.",
                flush=True
            )

            if uploaded != len(documents):
                raise RuntimeError("Chunk upload failed")

        print(
            f"Successfully uploaded all {len(chunks)} chunks.",
            flush=True
        )

    def wait_until_searchable(
        self,
        company: str,
        year: str,
        source_file: str,
        expected_count: int,
        max_attempts: int = 12
    ) -> None:

        if expected_count <= 0:
            raise ValueError("No chunks generated")

        company = company.replace("'", "''")
        year = str(year).replace("'", "''")
        source_file = source_file.replace("'", "''")

        filter_expr = (
            f"company eq '{company}' "
            f"and year eq '{year}' "
            f"and source_file eq '{source_file}'"
        )

        for attempt in range(max_attempts):

            results = self.client.search(
                search_text="*",
                filter=filter_expr,
                include_total_count=True,
                top=1
            )

            count = results.get_count() or 0

            print(
                f"Searchable chunks: {count}/{expected_count}",
                flush=True
            )

            if count >= expected_count:
                return

            if attempt < max_attempts - 1:
                time.sleep(5)

        raise RuntimeError(
            "Documents are not fully searchable yet"
        )


class Retriever:

    def __init__(self, client):
        self.client = client
        self.embeddings = get_embeddings()

    def invoke(
        self,
        query: str,
        company: str | None = None,
        year: int | None = None,
        top_k: int = 20,
        search_mode: str = "hybrid"
    ):

        if search_mode not in ("keyword", "vector", "hybrid"):
            raise ValueError("Invalid search mode")
        filter_expr = None

        if company and year:

            company = company.replace("'", "''")

            filter_expr = (
                f"company eq '{company}' "
                f"and year eq '{year}'"
            )


        vector_query = None
        if search_mode in ("vector", "hybrid"):

            query_vector = self.embeddings.embed_query(query)

            vector_query = VectorizedQuery(
                vector=query_vector,
                k_nearest_neighbors=50,
                fields="content_vector"
            )

        results = self.client.search(
            search_text=query if search_mode != "vector" else None,
            vector_queries=[vector_query] if vector_query else None,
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