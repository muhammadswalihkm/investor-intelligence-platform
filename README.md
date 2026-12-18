# AI-Powered Investor Intelligence Platform

A work-in-progress financial document analysis platform using Python,
Retrieval-Augmented Generation (RAG), and Microsoft Azure services.

## Overview

The project aims to extract financial KPIs and insights from annual
reports and enable conversational analysis of financial documents.

## Current Progress

- PDF-to-Markdown conversion
- Embedding-based semantic chunking
- Azure OpenAI embedding integration
- Document indexing using Azure AI Search
- BM25-based keyword retrieval
- RAG and structured KPI extraction experiments
- Azure PostgreSQL database creation and connectivity

## Technology Stack

- Python
- Azure OpenAI
- Azure AI Search
- LangChain
- PostgreSQL
- Pydantic

## Architecture

PDF -> Markdown -> Semantic Chunking -> Azure AI Search

Retrieved Context -> LLM -> Financial Insights

PostgreSQL is being integrated for persistent KPI storage.

## Project Structure

- ingestion/    : Document conversion and processing
- vectorstore/  : Document indexing and retrieval
- llm/          : Azure OpenAI integration
- rag/          : Retrieval-augmented generation
- database/     : PostgreSQL integration
- data/         : Local annual reports and processed documents
- test_*.py     : Component-level experiments and integration tests

## Local Setup

1. Create and activate a Python virtual environment.
2. Install dependencies using pip install -r requirements.txt.
3. Copy .env.example to .env.
4. Configure the required Azure and PostgreSQL credentials.
5. Provision the necessary cloud resources.
6. Add sample annual reports locally for document-processing tests.

## Planned Improvements

- Complete persistent KPI storage and retrieval
- FastAPI backend
- Financial dashboard
- Conversational AI analyst
- Source citations and retrieval evaluation
- Token-aware batching and error handling
- Agentic workflows
- Containerization and deployment

## Project Status

Under active development as a hands-on AI engineering learning project.

Credentials, virtual environments, and annual report data are excluded
from version control.
