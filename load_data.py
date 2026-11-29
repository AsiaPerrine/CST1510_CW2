"""
load_data.py - Week 10: fill the database. Safe to run again.

Run it: python load_data.py
"""

from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file

# Set the location of the DATA folder
DATA_FOLDER = Path(__file__).parent / "DATA"


if __name__ == "__main__":

    # Connect to the database
    conn = connect_database()

    # Create the users table
    create_user_table(conn)

    # Set the location of the CSV file
    csv_file = DATA_FOLDER / "raw.csv"

    # Check if the CSV file exists
    if csv_file.exists():

        # Load the CSV data into the database
        load_csv(conn, csv_file)

        # Display the number of records loaded
        print(f"Loaded {count_records(conn)} rows into the records table.")

    else:
        print("DATA/raw.csv not found - run fetch_data.py first.")

    # Transfer existing users into the database
    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")

    # Display the number of users transferred
    print(f"Moved {moved} user(s) from users.txt into the users table.")

    # Close the database connection
    conn.close()