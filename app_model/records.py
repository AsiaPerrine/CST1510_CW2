"""
records.py - Week 10: your API data, stored in the 'records' table.

The table is created from raw.csv, so its columns are whatever your data has.
Each row can be found by its row_id (SQLite's built-in rowid).
"""

import pandas as pd

# Set the name of the database table
TABLE = "records"


def load_csv(conn, csv_path):
    """Copy a CSV file into the records table (replacing what was there). Returns the number of rows."""

    # Read the CSV file
    df = pd.read_csv(csv_path)

    # Copy the data into the database
    df.to_sql(TABLE, conn, if_exists="replace", index=False)

    # Return the number of records
    return len(df)


def get_columns(conn):
    """The column names of the records table."""

    cur = conn.cursor()

    # Get the column names without retrieving any rows
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")

    return [column[0] for column in cur.description]


def get_all_records(conn):
    """Every row, as a table, with a row_id column at the front."""

    # Retrieve all records with their row IDs
    return pd.read_sql(f"SELECT rowid AS row_id, * FROM {TABLE}", conn)


def count_records(conn):
    """Count the total number of records in the table."""

    cur = conn.cursor()

    # Count all the rows
    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")

    return cur.fetchone()[0]


def _check_column(conn, column):
    """A ? can protect a value but not a column NAME, so names are checked against the real list."""

    # Check if the column exists in the table
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):
    """Rows where a column contains some text."""

    # Check the column name
    _check_column(conn, column)

    # Search for records containing the given text
    sql = f"SELECT rowid AS row_id, * FROM {TABLE} WHERE {column} LIKE ?"

    return pd.read_sql(sql, conn, params=(f"%{text}%",))


def add_record(conn, values):
    """INSERT one row. 'values' is a dictionary {column: value}."""

    # Check that all column names are valid
    for column in values:
        _check_column(conn, column)

    # Prepare the column names and placeholders
    names = ", ".join(values)
    marks = ", ".join("?" for _ in values)

    cur = conn.cursor()

    # Insert the new record
    cur.execute(f"INSERT INTO {TABLE} ({names}) VALUES ({marks})", tuple(values.values()))

    conn.commit()


def update_record(conn, row_id, column, value):
    """UPDATE one value in one row. Returns how many rows changed (0 if the row_id does not exist)."""

    # Check the column name
    _check_column(conn, column)

    cur = conn.cursor()

    # Update a specific record using its row ID
    cur.execute(f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ?", (value, row_id))

    conn.commit()

    return cur.rowcount


def delete_record(conn, row_id):
    """DELETE one row. Returns how many rows were deleted."""

    cur = conn.cursor()

    # Delete a specific record using its row ID
    cur.execute(f"DELETE FROM {TABLE} WHERE rowid = ?", (row_id,))

    conn.commit()

    return cur.rowcount