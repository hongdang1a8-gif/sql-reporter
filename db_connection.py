import pyodbc
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_connection():
    """
    Establishes a connection to the SQL Server database.
    Returns a pyodbc connection object or None if failed.
    """
    server = os.getenv("DB_SERVER")
    database = os.getenv("DB_DATABASE")
    username = os.getenv("DB_USERNAME")
    password = os.getenv("DB_PASSWORD")
    
    # Connection string for SQL Server
    # Driver needs to be installed on the system (e.g., ODBC Driver 17 for SQL Server)
    connection_string = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"UID={username};"
        f"PWD={password}"
    )
    
    try:
        conn = pyodbc.connect(connection_string)
        return conn
    except Exception as e:
        print(f"Connection Error: {e}")
        return None
