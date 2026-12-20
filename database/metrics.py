import json
from psycopg2.extras import RealDictCursor
from database.postgres_sql import get_connection


def get_metrics(company: str, year: int):
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    query = """
    SELECT *
    FROM financial_metrics
    WHERE company = %s AND year = %s
    ORDER BY created_at DESC, id DESC
    LIMIT 1;
    """

    cursor.execute(query, (company, str(year)))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result is None:
        return None

    result = dict(result)

    result["risk_factors"] = json.loads(
        result["risk_factors"]
    )

    result["growth_drivers"] = json.loads(
        result["growth_drivers"]
    )

    return result