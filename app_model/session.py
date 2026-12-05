"""
session.py - Week 11: remember who is logged in.

Session state keeps login information between page reruns.
"""

import streamlit as st


def init_session():
    """Make sure the three login values exist."""

    # Set the default login values
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""


def log_in(username, role):
    """Remember the logged-in user's details."""

    # Store the user's login information
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():
    """Clear the user's login information."""

    # Reset the login values
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""


def require_login():
    """Prevent users from accessing protected pages without logging in."""

    init_session()

    # Check whether the user is logged in
    if not st.session_state["logged_in"]:
        st.warning("Please log in first: go to the Home page.")
        st.stop()

    # Display the username in the sidebar
    st.sidebar.write(f"Logged in as **{st.session_state['username']}**")