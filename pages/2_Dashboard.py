
"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.

Allows logged-in users to view repository statistics,
filter records and display charts.

Run it: streamlit run main.py
"""

# Question: Which repository language has the highest average number of GitHub stars?


import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login


# Configure the page
st.set_page_config(page_title="Dashboard", layout="wide")

# Make sure the user is logged in
require_login()

# Display the page title
st.title("Dashboard")

# Connect to the database and retrieve all records
conn = connect_database()
df = get_all_records(conn)

# Close the database connection
conn.close()

# Check if the database is empty
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()


# Choose what to look at

# Get the text columns
text_columns = list(df.select_dtypes(exclude="number").columns)

# Get the numerical columns, excluding row_id
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

# Allow the user to choose a category and a numerical value
category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)


# Filter

# Get the available values from the selected category
choices = sorted(df[category].dropna().unique())

# Allow the user to select multiple category values
chosen = st.sidebar.multiselect(
    f"Show these {category} values", choices, default=choices
)

# Keep the selected records and remove missing numerical values
df = df[df[category].isin(chosen)].dropna(subset=[value])

# Check if any records match the filters
if df.empty:
    st.warning("No rows match these filters.")
    st.stop()


# Headline numbers

# Create three columns for the statistics
c1, c2, c3 = st.columns(3)

# Display the total number of matching records
c1.metric("Rows", len(df))

# Display the average value
c2.metric(f"Average {value}", round(df[value].mean(), 2))

# Display the highest value
c3.metric(f"Highest {value}", df[value].max())

# Find the average number of stars for each language
average_stars = df.groupby("language")["stargazers_count"].mean()

# Check that language data is available
if not average_stars.empty:

    # Find the language with the highest average stars
    highest_language = average_stars.idxmax()

    # Display the language with the highest average
    st.metric("Language with highest average stars", highest_language)



# Charts

# Create two columns for the bar charts
left, right = st.columns(2)

# Display the number of records in each category
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())

# Display the average value for each category
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

# Display the numerical value of each record
st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))
