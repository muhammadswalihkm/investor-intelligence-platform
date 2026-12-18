from pathlib import Path
from ingestion.ingest_documents import parse_company_year

company, year = parse_company_year(
    Path("apple_2024")
)

print("Company:", company)
print("Year:", year)