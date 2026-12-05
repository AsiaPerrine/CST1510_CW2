
"""
pages/1_Data.py - Week 11: look at the data, search it and sort it.


"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login


# Configure the page
st.set_page_config(page_title="Data", layout="wide")

# Make sure the user is logged in
require_login()

# Display the page title
st.title("Data")

# Connect to the database
conn = connect_database()

# Retrieve all records from the database
try:
    df = get_all_records(conn)
except Exception:
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()


#Search 

# Create two columns for the search options
left, right = st.columns([1, 2])

# Allow the user to choose a column and enter search text
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")

# Search for matching records
if search_text:
    df = search_records(conn, search_column, search_text)



# Filter by GitHub stars 

# Check that there are matching records
if not df.empty:

    # Get the lowest and highest number of stars
    low = int(df["stargazers_count"].min())
    high = int(df["stargazers_count"].max())

    # Display the slider if the values are different
    if low < high:
        chosen = st.slider("GitHub stars range", low, high, (low, high))

        # Keep records within the selected range
        df = df[df["stargazers_count"].between(*chosen)]


# Sort 

# Allow the user to choose which column to sort
sort_column = st.selectbox("Sort by", df.columns)

# Allow the user to choose the sorting order
largest_first = st.checkbox("Largest first", value=True)

# Sort the records
df = df.sort_values(sort_column, ascending=not largest_first)


#Display data 

# Display the number of matching records
st.caption(f"Showing {len(df)} of {count_records(conn)} rows")

# Display the records in a table
st.dataframe(df, hide_index=True)

# Close the database connection
conn.close()
