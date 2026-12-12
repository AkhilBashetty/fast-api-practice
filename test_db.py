from database import get_connection

conn=get_connection()
print("Database connection is sucessfull...")
conn.close()