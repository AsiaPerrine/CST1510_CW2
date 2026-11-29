"""
db.py - Week 10: how the project connects to the database.
"""
import sqlite3
from pathlib import Path

# Set the location of the database file
DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


def connect_database(path=DB_PATH):
    """Open the database file and return the connection."""

    # Create the DATA folder if it does not exist
    path.parent.mkdir(exist_ok=True)

    # Connect to the database
    return sqlite3.connect(path)