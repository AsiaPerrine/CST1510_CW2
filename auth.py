"""
auth.py - Week 9: register and log in from the terminal.


"""

from pathlib import Path

import bcrypt

# Location of the users file
USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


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

    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def user_exists(username, path=USERS_FILE):
    """True if this username is already in the file."""

    # Check if the users file exists
    if not path.exists():
        return False

    # Read the users file
    with open(path, "r") as file:
        for line in file:
            stored_name, _ = line.strip().split(",", 1)

            # Compare usernames without checking letter case
            if stored_name.lower() == username.lower():
                return True

    return False


def register_user(username, password, path=USERS_FILE):
    """Validate the username and password and register a new user."""

    # Remove extra spaces from the username
    username = username.strip()

    # Check if the username is empty
    if username == "":
        return False, "Username cannot be empty."

    # Check the minimum username length
    if len(username) < 4:
        return False, "Username must be at least 4 characters."

    # Allow only letters and numbers
    if not username.isalnum():
        return False, "Username must contain only letters and numbers."

    # Prevent usernames containing only numbers
    if username.isdigit():
        return False, "Username cannot contain only numbers."

    # Check the password length
    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    # Check if the username already exists
    if user_exists(username, path):
        return False, "That username is already taken."

    # Create the DATA folder if needed
    path.parent.mkdir(exist_ok=True)

    # Save the username and hashed password
    with open(path, "a") as file:
        file.write(f"{username},{generate_hash(password)}\n")

    return True, "Registered. You can log in now."


def login_user(username, password, path=USERS_FILE):
    """Check a username and password. Returns (True or False, a message)."""

    # Check if the users file exists
    if path.exists():

        # Read the stored usernames and hashes
        with open(path, "r") as file:
            for line in file:
                stored_name, stored_hash = line.strip().split(",", 1)

                # Check if the username matches
                if stored_name.lower() == username.strip().lower():

                    # Check if the password is correct
                    if is_valid_hash(password, stored_hash):
                        return True, "Welcome back!"

                    break

    # Use the same message for an incorrect username or password
    return False, "Wrong username or password."


def main():
    """Display the registration and login menu."""

    while True:

        # Display the menu
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("> ")

        # Exit the program
        if choice == "3":
            print("Goodbye!")
            break

        # Ask for the username and password
        if choice in ("1", "2"):
            name = input("Username: ")
            password = input("Password: ")

            # Register a new user
            if choice == "1":
                ok, message = register_user(name, password)

            # Log in an existing user
            else:
                ok, message = login_user(name, password)

            # Display the result
            print(("OK: " if ok else "NO: ") + message)


# Run the program
if __name__ == "__main__":
    main()