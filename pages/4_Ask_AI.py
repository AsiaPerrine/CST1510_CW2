"""
pages/4_Ask_AI.py - Week 12: chat with an AI about your data.

Allows users to ask questions about the GitHub repositories dataset.
"""

# Import the required libraries
import os
import streamlit as st

# Import the AI functions and provider
from app_model.ai import AI_PROVIDER, ask_ai

# Import the database connection
from app_model.db import connect_database

# Import the function to retrieve records
from app_model.records import get_all_records

# Import the login protection function
from app_model.session import require_login


#Page configuration 

# Configure the page title and layout
st.set_page_config(page_title="Ask AI", layout="wide")

# Make sure the user is logged in
require_login()


#API key retrieval 

def find_api_key():
    """Look in an environment variable first, then in .streamlit/secrets.toml."""

    # Check for the API key in environment variables
    key = os.environ.get("AI_API_KEY")

    if key:
        return key

    # Check the Streamlit secrets file
    try:
        return st.secrets["AI_API_KEY"]

    except Exception:
        # Return None if the API key is not found
        return None


 #Page title and API key validation 

# Display the page title and AI provider
st.title("Ask AI about your data")
st.caption(f"Provider: {AI_PROVIDER}")

# Retrieve the API key
api_key = find_api_key()

# Check whether the API key is available
if not api_key:
    st.info(
        "This page needs an API key.\n\n"
        "1. Get a free key at console.groq.com (or use an OpenAI key).\n"
        "2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.\n"
        "3. Paste your key in it, then restart the app."
    )
    st.stop()

# Load the dataset

# Connect to the database
conn = connect_database()

# Retrieve all records
df = get_all_records(conn)

# Close the database connection
conn.close()

# Check whether the dataset is empty
if df.empty:
    st.info("The database is empty. Run `python load_data.py` first.")
    st.stop()


#Conversation history

# Initialise an empty chat history if it does not exist
if "chat" not in st.session_state:
    st.session_state["chat"] = []

# Display previous chat messages
for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])


#Chat interface and AI response

# Allow the user to enter a question
question = st.chat_input("Ask a question about the data")

# Check whether the user has submitted a question
if question:

    # Display the user's question
    with st.chat_message("user"):
        st.write(question)

    # Display a loading message while the AI responds
    with st.spinner("Thinking..."):
        answer = ask_ai(question, df, api_key, st.session_state["chat"])

    # Display the AI's answer
    with st.chat_message("assistant"):
        st.write(answer)

    # Save the question and answer in the conversation history
    st.session_state["chat"] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]

# Clear chat

# Display the clear chat button when messages exist
if st.session_state["chat"] and st.button("Clear chat"):

    # Reset the conversation history
    st.session_state["chat"] = []

    # Refresh the page
    st.rerun()