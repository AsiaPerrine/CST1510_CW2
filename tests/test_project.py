"""
tests/test_project.py - Week 12 (optional):
Automatic checks that need no internet and no API key.

Run it: python -m pytest
"""

import pandas as pd

# Import project functions
from app_model.ai import ask_ai, build_data_summary
from app_model.db import connect_database
from app_model.records import (
    add_record,
    count_records,
    delete_record,
    get_all_records,
    search_records,
    update_record,
)
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user


# ---- Temporary database functions ----

def make_db(tmp_path):
    """Create a fresh, empty database for each test."""
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    return conn


def make_records(tmp_path):
    """Create a temporary database containing sample records."""
    conn = make_db(tmp_path)
    pd.DataFrame({"name": ["a", "b"], "score": [1.0, 2.0]}).to_sql(
        "records", conn, index=False
    )
    return conn


# ---- User authentication tests ----

def test_register_then_login(tmp_path):
    """Test successful registration and login."""
    conn = make_db(tmp_path)

    assert register_user(conn, "Anna", "longenough1")[0] is True
    assert login_user(conn, "Anna", "longenough1")[0] is True

# def test_register_then_login(tmp_path):
#     """Test successful registration and login."""

#     conn = make_db(tmp_path)

#     assert register_user(conn, "anna", "longenough1")[0] is True
#     assert login_user(conn, "anna", "longenough1")[0] is False

def test_wrong_password_is_refused(tmp_path):
    """Test that an incorrect password is refused."""
    conn = make_db(tmp_path)

    assert register_user(conn, "Anna", "longenough1")[0] is True
    assert login_user(conn, "Anna", "not-the-password")[0] is False


def test_duplicate_username_is_refused(tmp_path):
    """Test that duplicate usernames are refused."""
    conn = make_db(tmp_path)

    assert register_user(conn, "Anna", "longenough1")[0] is True
    assert register_user(conn, "ANNA", "longenough1")[0] is False

def test_password_is_not_stored_as_plain_text(tmp_path):
    """Test that passwords are not stored as plain text."""
    conn = make_db(tmp_path)

    assert register_user(conn, "Anna", "longenough1")[0] is True
    assert "longenough1" not in get_user(conn, "Anna")[2]

# ---- Data management tests ----

def test_add_update_delete(tmp_path):
    """Test adding, updating and deleting records."""

    conn = make_records(tmp_path)

    # Add a new record
    add_record(conn, {"name": "c", "score": 3.0})
    assert count_records(conn) == 3

    # Update an existing record
    update_record(conn, 1, "score", 9.0)
    assert get_all_records(conn).iloc[0]["score"] == 9.0

    # Delete a record
    delete_record(conn, 1)
    assert count_records(conn) == 2


def test_search_finds_a_known_row(tmp_path):
    """Test that searching returns the correct record."""

    conn = make_records(tmp_path)

    assert len(search_records(conn, "name", "a")) == 1


def test_unknown_column_is_blocked(tmp_path):
    """Test that an invalid column name is refused."""

    conn = make_records(tmp_path)

    try:
        search_records(conn, "score; DROP TABLE records", "x")
        assert False, "should have raised an error"
    except ValueError:
        pass


# ---- AI testing: fake client ----

class FakeClient:
    """Simulate an AI client without using the internet."""

    def __init__(self):
        """Initialise the fake client."""
        self.sent = None
        self.chat = self
        self.completions = self

    def create(self, **kwargs):
        """Return a fake AI response."""

        # Store the messages sent to the AI
        self.sent = kwargs["messages"]

        # Create a fake message
        message = type("Message", (), {"content": "fake answer"})()

        # Create a fake choice
        choice = type("Choice", (), {"message": message})()

        # Return the fake response
        return type("Response", (), {"choices": [choice]})()

    # ---- AI function tests ----

def test_summary_mentions_rows_and_columns():
    """Check that the summary includes rows and column names."""

    text = build_data_summary(pd.DataFrame({"x": [1, 2, 3]}))
    assert "3 rows" in text and "x" in text


def test_summary_counts_the_categories():
    """Check that categories are counted correctly."""

    text = build_data_summary(
        pd.DataFrame({"kind": ["cat", "cat", "dog"]})
    )
    assert "cat: 2" in text and "dog: 1" in text


def test_ask_ai_sends_the_question_and_returns_the_answer():
    """Check that the AI receives the question and returns an answer."""

    client = FakeClient()

    answer = ask_ai(
        "How many rows?",
        pd.DataFrame({"x": [1, 2]}),
        client=client
    )

    assert answer == "fake answer"
    assert client.sent[-1] == {
        "role": "user",
        "content": "How many rows?"
    }


def test_ask_ai_without_a_key_does_not_crash():
    """Check that a missing API key is handled correctly."""

    assert "No API key" in ask_ai(
        "hi", pd.DataFrame({"x": [1]})
    )

# ---- Additional test ----

def test_numeric_username_is_refused(tmp_path):
    """Check that a username containing only numbers is refused."""

    conn = make_db(tmp_path)

    assert register_user(conn, "12345", "longenough1")[0] is False


    # ---- Improvement 1: Username validation tests ----
# Test the new username requirements introduced using regex.

def test_lowercase_username_is_refused(tmp_path):
    """Check that a username must start with a capital letter."""
    conn = make_db(tmp_path)
    assert register_user(conn, "anna", "longenough1")[0] is False


def test_short_username_is_refused(tmp_path):
    """Check that a username must contain at least 3 characters."""
    conn = make_db(tmp_path)
    assert register_user(conn, "AB", "longenough1")[0] is False


def test_special_character_username_is_refused(tmp_path):
    """Check that invalid special characters are refused."""
    conn = make_db(tmp_path)
    assert register_user(conn, "Anna@123", "longenough1")[0] is False


def test_valid_username_is_accepted(tmp_path):
    """Check that a correctly formatted username is accepted."""
    conn = make_db(tmp_path)
    assert register_user(conn, "Anna_123", "longenough1")[0] is True

def test_long_username_is_refused(tmp_path):
    """Check that usernames cannot exceed 20 characters."""
    conn = make_db(tmp_path)
    assert register_user(conn, "A" * 21, "longenough1")[0] is False