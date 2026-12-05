"""
pages/3_Manage.py - Week 11: add, edit and delete rows.

"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login


# Configure the page
st.set_page_config(page_title="Manage", layout="wide")

# Make sure the user is logged in
require_login()

# Display the page title
st.title("Manage the data")

# Connect to the database
conn = connect_database()

# Retrieve all records
df = get_all_records(conn)

# Check if the database is empty
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# Get the column names
columns = get_columns(conn)

# Check which columns contain numerical values
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

# Create three tabs for managing records
add_tab, edit_tab, delete_tab = st.tabs(
    ["Add a row", "Edit a value", "Delete a row"]
)


# Add a record

with add_tab:
    with st.form("add_form"):

        # Store the values entered by the user
        values = {}

        # Create an input box for each column
        for column in columns:

            # Use a number box for numerical columns
            if is_number[column]:
                values[column] = st.number_input(column, value=0.0)

            # Use a text box for other columns
            else:
                values[column] = st.text_input(column)

        # Add the record when the button is clicked
        if st.form_submit_button("Add row"):
            add_record(conn, values)
            st.success("Row added.")


# Edit a record

with edit_tab:

    # Enter the row ID of the record to edit
    row_id = st.number_input(
        "row_id (shown on the Data page)",
        min_value=1,
        step=1,
        key="edit_id"
    )

    # Choose the column to change
    column = st.selectbox(
        "Column to change", columns, key="edit_col"
    )

    # Enter the new value
    if is_number[column]:
        new_value = st.number_input(
            "New value", value=0.0, key="edit_number"
        )
    else:
        new_value = st.text_input(
            "New value", key="edit_text"
        )

    # Save the updated value
    if st.button("Save change"):
        if update_record(conn, int(row_id), column, new_value):
            st.success("Updated.")
        else:
            st.error("No row has that id.")


# Delete a record

with delete_tab:

    # Enter the row ID of the record to delete
    delete_id = st.number_input(
        "row_id of the row to delete",
        min_value=1,
        step=1,
        key="delete_id"
    )

    # Ask the user to confirm the deletion
    sure = st.checkbox("Yes, delete it for good")

    # Enable the delete button only after confirmation
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")


# Close the database connection
conn.close()