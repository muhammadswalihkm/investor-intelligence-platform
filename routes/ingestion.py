import os
import re
import shutil
import uuid
import logging
from pathlib import Path

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    BackgroundTasks
)

from llm.azure_openai import get_embeddings
from vectorstore.azure_ai_search import AzureAISearchVectorStore
from ingestion.ingest_documents import ingest_document

router = APIRouter()
logger = logging.getLogger(__name__)

jobs = {}


def process_report(job_id: str, file_path: str):

    jobs[job_id]["status"] = "processing"

    try:
        embeddings = get_embeddings()

        vector_store = AzureAISearchVectorStore(
            endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
            api_key=os.getenv("AZURE_SEARCH_API_KEY"),
            index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
        )

        ingest_document(
            pdf_path=file_path,
            embeddings=embeddings,
            vector_store=vector_store
        )

        jobs[job_id]["status"] = "completed"
        jobs[job_id]["message"] = "Report processed successfully"

    except Exception:
        logger.exception("Report processing failed: %s", job_id)

        jobs[job_id]["status"] = "failed"
        jobs[job_id]["message"] = "Report processing failed"


@router.post("/upload", status_code=202)
def upload_report(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):

    filename = file.filename or ""

    if not re.fullmatch(r"[a-zA-Z0-9-]+_\d{4}\.pdf", filename):
        raise HTTPException(
            status_code=400,
            detail="Use filename format company_year.pdf"
        )

    upload_dir = Path("data/raw")
    upload_dir.mkdir(parents=True, exist_ok=True)

    file_path = upload_dir / filename

    try:
        with open(file_path, "xb") as buffer:
            shutil.copyfileobj(file.file, buffer)

    except FileExistsError:
        raise HTTPException(
            status_code=409,
            detail="File already exists"
        )

    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        "status": "pending",
        "filename": filename,
        "message": "Report accepted for processing"
    }

    background_tasks.add_task(
        process_report,
        job_id,
        str(file_path)
    )

    return {
        "job_id": job_id,
        "status": "pending",
        "filename": filename,
        "message": "Report accepted for processing"
    }


@router.get("/jobs/{job_id}")
def get_job_status(job_id: str):

    if job_id not in jobs:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return jobs[job_id]