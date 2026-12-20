from pydantic import BaseModel, Field

from vectorstore.azure_ai_search import Retriever

from llm.azure_openai import get_structured_completion

import time

class FinancialMetrics(BaseModel):
    revenue: str | int | None = Field(None, alias="Revenue")

    net_income: str | int | None = Field(None, alias="Net Income")

    operating_income: str | int | None = Field(None, alias="Operating Income")

    cash_flow: str | int | None = Field(None, alias="Cash Flow from Operating Activities")

    total_assets: str | int | None = Field(None, alias="Total Assets")

    total_liabilities: str | int | None = Field(None, alias="Total Liabilities")

    risk_factors: str | list[str] | None = Field(None, alias="Top Risk Factors")

    growth_drivers: str | list[str] | None = Field(None, alias="Top Growth Drivers")

def retrieve_context(
    retriever: Retriever,
    company: str,
    year: int
) -> str:

    query = f"""
    Annual report financial statements,
    income statement,
    balance sheet,
    cash flow statement,
    risks,
    growth drivers,
    financial performance
    for {company} fiscal year {year}
    """

    documents = []
    max_attempts = 12

    for attempt in range(max_attempts):

        documents = retriever.invoke(
            query=query,
            company=company,
            year=year,
            top_k=20
        )

        if documents:
            break

        print(
            f"No documents found. Attempt {attempt + 1}/{max_attempts}",
            flush=True
        )

        if attempt < max_attempts - 1:
            time.sleep(5)

    if not documents:
        raise RuntimeError(
            "No searchable documents found after retries."
        )

    return "\n\n".join(
        doc.page_content
        for doc in documents
    )

def build_extraction_prompt(
    context: str,
    company: str,
    year: int
) -> str:

    return f"""
    Extract the following financial metrics for
    {company} for fiscal year {year}.

    - Revenue
    - Net Income
    - Operating Income
    - Cash Flow from Operating Activities
    - Total Assets
    - Total Liabilities
    - Top Risk Factors
    - Top Growth Drivers

    Use only the provided context.
    Do not invent financial values.
    If information is unavailable, return null.
    Include currency and units for financial values.
    Ensure all metrics belong to the requested fiscal year.

    Context:
    {context}
    """

def extract_financial_metrics(
    retriever: Retriever,
    company: str,
    year: int
) -> FinancialMetrics:

    context = retrieve_context(
        retriever=retriever,
        company=company,
        year=year
    )

    prompt = build_extraction_prompt(
        context=context,
        company=company,
        year=year
    )

    metrics = get_structured_completion(
        prompt=prompt,
        response_model=FinancialMetrics
    )

    return metrics