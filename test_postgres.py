from database.postgres_sql import get_connection

conn = get_connection()

print("Successfully connected to PostgreSQL")

cursor = conn.cursor()

cursor.execute("SELECT current_database();")

result = cursor.fetchone()

print("Current database:", result[0])

cursor.close()
conn.close()