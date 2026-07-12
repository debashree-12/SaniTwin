from database_connection import get_connection

print("="*60)
print("DATABASE CONNECTION TEST")
print("="*60)

try:

    conn = get_connection()

    print("Database Connected Successfully")

    conn.close()

except Exception as e:

    print("Connection Failed")

    print(e)