# app/db.py
import mysql.connector
import os

def get_db_connection():
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''),
        database=os.getenv('DB_NAME', 'book_api'),
        auth_plugin=os.getenv('DB_AUTH_PLUGIN', 'mysql_native_password')
    )
    return conn
