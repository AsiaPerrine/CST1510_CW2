"""
schema.py - Week 10: create the tables.
"""


def create_user_table(conn):
    """Create the users table if it is not there yet."""

    # Create a cursor to execute SQL commands
    cur = conn.cursor()

    # Create the users table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role          TEXT DEFAULT 'user'
        )
    """)

    # Save the changes to the database
    conn.commit()