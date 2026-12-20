from rag.kpi_extractor_rag import FinancialMetrics
from database.save_metrics import save_metrics

metrics = FinancialMetrics.model_validate({
    "Revenue": "$391,035 million USD",
    "Net Income": "$93,736 million USD",
    "Operating Income": "$123,216 million USD",
    "Cash Flow from Operating Activities": "$118,254 million USD",
    "Total Assets": "$364,980 million USD",
    "Total Liabilities": "$308,030 million USD",
    "Top Risk Factors": ["Supply chain disruption"],
    "Top Growth Drivers": ["Services revenue growth"]
})

save_metrics(
    company="apple",
    year=2024,
    metrics=metrics
)