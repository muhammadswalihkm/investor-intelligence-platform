from database.postgres_sql import get_connection

conn = get_connection()
conn.autocommit = True

cursor = conn.cursor()

cursor.execute("CREATE DATABASE financial_intelligence;")

print("Database created successfully")

cursor.close()
conn.close()