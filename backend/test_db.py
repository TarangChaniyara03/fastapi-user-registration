from database import get_db_connection, close_connection

# Test connection
conn = get_db_connection()
if conn:
    print("✅ Database connection successful!")
    close_connection(conn)
else:
    print("❌ Database connection failed!")