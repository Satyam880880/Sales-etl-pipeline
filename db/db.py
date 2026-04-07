import sqlite3

def get_connection():
    """
    Returns a connection to the SQLite database.
    Creates 'sales.db' if it doesn't exist.
    """
    conn = sqlite3.connect("sales.db")
    return conn