"""
main.py - Week 11: the home page.

Allows users to register, log in and log out.

Run it: streamlit run main.py
"""

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user


# ---- Page configuration ----

# Set the browser page title and layout
st.set_page_config(page_title="CST1510 Data App", layout="wide")

# Initialise the session state
init_session()

# Connect to the database and create the users table
conn = connect_database()
create_user_table(conn)

# Display the application title
st.title("CST1510 Data App")


# ---- Logged-in user ----

# Check whether the user is already logged in
if st.session_state["logged_in"]:

    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")

    # Allow the user to log out
    if st.button("Log out"):
        log_out()
        st.rerun()

else:

    # Create two tabs for login and registration
    login_tab, register_tab = st.tabs(["Log in", "Register"])


    # ---- Login form ----

    with login_tab:

        # Create the login form
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")

        # Check the login details
        if submitted:
            ok, message = login_user(conn, username, password)

            if ok:
                user = get_user(conn, username.strip())

                # Store the username and role in session state
                log_in(user[1], user[3])
                st.rerun()

            else:
                st.error(message)


    # ---- Registration form ----

    with register_tab:

        # Create the registration form
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input(
                "Choose a password (8+ characters)",
                type="password"
            )
            confirm = st.text_input(
                "Confirm password",
                type="password"
            )
            registered = st.form_submit_button("Register")

        # Check the registration details
        if registered:

            # Check whether both passwords match
            if new_password != confirm:
                st.error("The two passwords do not match.")

            else:
                ok, message = register_user(
                    conn, new_name, new_password
                )

                if ok:
                    st.success(message)

                else:
                    st.error(message)


# Close the database connection
conn.close()