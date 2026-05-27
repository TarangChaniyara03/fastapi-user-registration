import mysql.connector
from mysql.connector import Error

# Database configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Tarang2311",  # ← Change this to your MySQL password
    "database": "user_registration",
    "port": 3306
}

# Function to get database connection
def get_db_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            print("Successfully connected to MySQL database")
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

# Function to close connection
def close_connection(connection):
    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection closed")