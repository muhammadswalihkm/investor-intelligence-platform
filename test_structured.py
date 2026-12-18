from pydantic import BaseModel
from llm.azure_openai import get_structured_completion


class FinancialMetrics(BaseModel):
    company: str
    year: int
    revenue: float
    unit: str


prompt = """
Apple reported total revenue of
391035 million USD in 2024.
Extract the financial information.
"""

metrics = get_structured_completion(
    prompt=prompt,
    response_model=FinancialMetrics
)

print(metrics)
print(metrics.revenue)