import mysql.connector  # Import the correct module

def connect_db():
    return mysql.connector.connect(
        host="localhost",       # Database host (e.g., "localhost")
        user="root",            # Database username (e.g., "root")
        password="",            # Database password (empty string if none)
        database="ptrs"         # The name of your database
    )