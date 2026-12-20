import json
from database.postgres_sql import get_connection

def save_metrics(company: str, year: int, metrics):
    financial_values = [
        metrics.revenue,
        metrics.net_income,
        metrics.operating_income,
        metrics.cash_flow,
        metrics.total_assets,
        metrics.total_liabilities
    ]

    if not any(financial_values):
        raise ValueError(
            "Extraction failed: All financial metrics are empty."
        )
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO financial_metrics (
        company,
        year,
        revenue,
        net_income,
        operating_income,
        cash_flow,
        total_assets,
        total_liabilities,
        risk_factors,
        growth_drivers
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
    """

    values = (
        company,
        str(year),
        metrics.revenue,
        metrics.net_income,
        metrics.operating_income,
        metrics.cash_flow,
        metrics.total_assets,
        metrics.total_liabilities,
        json.dumps(metrics.risk_factors),
        json.dumps(metrics.growth_drivers)
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    print("Financial metrics saved successfully.")