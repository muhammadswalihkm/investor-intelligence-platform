from pathlib import Path
from ingestion.pdf_to_markdown import PDFToMarkdownConverter
from ingestion.semantic_chunker import chunk_markdown

import os
from dotenv import load_dotenv
from llm.azure_openai import get_embeddings
from vectorstore.azure_ai_search import AzureAISearchVectorStore

from rag.kpi_extractor_rag import extract_financial_metrics
from database.save_metrics import save_metrics
from vectorstore.azure_ai_search import Retriever


load_dotenv()


def parse_company_year(pdf_file: Path) -> tuple[str, str]:

    stem = pdf_file.stem
    parts = stem.split("_")

    if parts and parts[0].isdigit():
        year = parts[0]
        company = parts[-1]

    elif len(parts) >= 2:
        company = parts[0]
        year = parts[1]

    else:
        company = stem
        year = ""

    return company, year



def ingest_document(pdf_path: str, embeddings, vector_store) -> None:

    pdf_file = Path(pdf_path)

    company, year = parse_company_year(pdf_file)

    print(f"Ingesting {pdf_file.name}")
    print(f"Company: {company}, Year: {year}")

    converter = PDFToMarkdownConverter()

    markdown_file = converter.convert_pdf(
        pdf_path=pdf_path,
        output_dir="data/markdown"
    )

    chunks = chunk_markdown(
        markdown_file=markdown_file,
        embeddings=embeddings
    )

    print(f"Generated {len(chunks)} chunks")

    vector_store.upload_chunks(
        chunks=chunks,
        embeddings=embeddings,
        company=company,
        year=year,
        source_file=pdf_file.name
    )


    vector_store.wait_until_searchable(
        company=company,
        year=year,
        source_file=pdf_file.name,
        expected_count=len(chunks)
    )
    
    retriever = Retriever(vector_store.client)

    metrics = extract_financial_metrics(
        retriever=retriever,
        company=company,
        year=int(year)
    )

    save_metrics(
        company=company,
        year=int(year),
        metrics=metrics
    )




def ingest_directory(input_dir: str) -> None:

    embeddings = get_embeddings()

    vector_store = AzureAISearchVectorStore(
        endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
        api_key=os.getenv("AZURE_SEARCH_API_KEY"),
        index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
    )

    pdf_files = list(Path(input_dir).glob("*.pdf"))

    print(f"Found {len(pdf_files)} PDF(s)")

    for pdf_file in pdf_files:
        ingest_document(
            pdf_path=str(pdf_file),
            embeddings=embeddings,
            vector_store=vector_store
        )
if __name__ == "__main__":
    ingest_directory("data/raw")