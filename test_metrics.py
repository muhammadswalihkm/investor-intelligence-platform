from rag.kpi_extractor_rag import FinancialMetrics

data = {
    "Revenue": 391035,
    "Net Income": 93736,
    "Top Risk Factors": [
        "Supply chain disruption",
        "Intense competition"
    ]
}

metrics = FinancialMetrics(**data)

print(metrics.revenue)
print(metrics.net_income)
print(metrics.operating_income)
print(metrics.risk_factors)