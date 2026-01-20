from db_connection import get_connection

conn = get_connection()
print("✅ Connected to PostgreSQL!")

cursor = conn.cursor()
cursor.execute("SELECT version();")
print("PostgreSQL version:", cursor.fetchone())

cursor.close()
conn.close()
