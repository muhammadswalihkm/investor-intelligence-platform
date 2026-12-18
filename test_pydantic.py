from pydantic import BaseModel


class FinancialMetrics(BaseModel):
    company: str
    year: int
    revenue: float
    unit: str


metrics = FinancialMetrics(
    company="Apple",
    year=2024,
    revenue=391035,
    unit="USD millions"
)

print(metrics)
print(metrics.revenue)
print(type(metrics.revenue))