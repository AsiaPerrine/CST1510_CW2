"""
users.py - Week 10: everything about users, now stored in the database.

generate_hash and is_valid_hash are the Week 9 functions, unchanged.
register_user and login_user keep the same shape: they return (True or False, message).
"""

import sqlite3
import re  # Used for input validation with regular expressions
import bcrypt
#start
# Improvement 1: Username validation using Regex
# Improves the Week 10 registration process by checking username
# length, allowed characters and the capital letter requirement.
# Reference: https://docs.python.org/3/library/re.html

def validate_username(username):
    """Check whether the username follows the required format."""

    # Remove extra spaces
    username = username.strip()

    # Check if the username is empty
    if username == "":
        return False, "Username cannot be empty."

    # Check if the username contains only numbers
    if username.isdigit():
        return False, "Username cannot contain only numbers."

    # Check the username format using regex
    if not re.fullmatch(r"[A-Z][A-Za-z0-9_]{2,19}", username):
        return False, (
            "Username must contain 3-20 characters, start with "
            "a capital letter and contain only letters, numbers or underscores."
        )

    return True, "Valid username."


#end
# Passwords (Week 9)

def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""

    # Convert the password into bytes
    byte_password = password.encode("utf-8")

    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)

    # Convert the hash back into text
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""

    # Check if the password matches the hash
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


#  SQL: create, read, update, delete
def add_user(conn, username, password_hash, role="user"):
    """INSERT one user. Raises sqlite3.IntegrityError if the username is taken."""

    cur = conn.cursor()

    # Add a new user to the database
    cur.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role),
    )

    conn.commit()


def get_user(conn, username):
    """SELECT one user: (id, username, password_hash, role), or None."""

    cur = conn.cursor()

    # Find a user by username
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cur.fetchone()


def get_all_users(conn):
    """SELECT every user."""

    cur = conn.cursor()

    # Retrieve all users
    cur.execute("SELECT * FROM users")
    return cur.fetchall()


def update_role(conn, username, new_role):
    """UPDATE one user's role."""

    cur = conn.cursor()

    # Change the role of a specific user
    cur.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()


def delete_user(conn, username):
    """DELETE one user. (Without the WHERE it would delete everybody!)"""

    cur = conn.cursor()

    # Delete a specific user
    cur.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()


#  Register and log in (Week 9, now using the database)

def register_user(conn, username, password):
    """Add a new user. Returns (True or False, a message)."""

    # Remove extra spaces from the username
    username = username.strip()

    # Improvement 1: Username validation using regex
    # Replace the previous username checks with a reusable validation function.


    # Validate the username
    ok, message = validate_username(username)

    if not ok:
        return False, message

    # Check the password length
    if len(password) < 8:
        return False, "Password must be at least 8 characters."


    # Try to register the user with a hashed password
    try:
        add_user(conn, username, generate_hash(password))

    # Handle duplicate usernames
    except sqlite3.IntegrityError:
        return False, "That username is already taken."

    return True, "Registered. You can log in now."


def login_user(conn, username, password):
    """Check a username and password. Returns (True or False, a message)."""

    # Find the user in the database
    user = get_user(conn, username.strip())

    # Check if the user exists and the password is correct
    if user is not None and is_valid_hash(password, user[2]):
        return True, "Welcome back!"

    return False, "Wrong username or password."


def migrate_users_file(conn, path):
    """Copy the users from the Week 9 users.txt into the database. Returns how many were added."""

    # Check if the users file exists
    if not path.exists():
        return 0

    added = 0

    # Read the existing users file
    with open(path, "r") as file:
        for line in file:
            name, password_hash = line.strip().split(",", 1)

            # Add the user if they are not already registered
            if get_user(conn, name) is None:
                add_user(conn, name, password_hash)
                added += 1

    # Return the number of users added
    return added