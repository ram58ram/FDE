## creating a db connection and returning connection string

import os
import dotenv
import psycopg
from psycopg.rows import dict_row

dotenv.load_dotenv("./.env")

db_connection = os.getenv("DATABASE_URL")

def get_connection():
 try: 
    conn = psycopg.connect(db_connection, row_factory=dict_row)
    print("Connection to database successful")
    return conn
 except Exception as e:
    print("Error connecting to the database:" , e)
    return None

print("Database connection string:", db_connection)