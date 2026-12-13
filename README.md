<div align="center">

# Project Name

**An dashboard for viewing, analysing and managing GitHub repository data using Streamlit.**


[![Python](https://img.shields.io/badge/python-3.14.7-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)


[Live App](https://your-app.streamlit.app) · [Demo Video](https://link-to-video) · [Report a Bug](https://github.com/your-username/your-repo/issues)

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

Two or three sentences: the problem the app solves, who it is for, and the data set it uses (with its source).

This project was developed for CST1510 Coursework Two. 
It uses Streamlit to allow users to view, analyse and manage data from GitHub repositories.
The dashboard also includes an AI assistant that allows users to ask questions about the dataset.

**Data source:** [GitHub REST API](https://api.github.com/orgs/python/repos)

## Features

- **Registration and login:** Users can create an account and log in securely.
- **Username validation:** Ensures that usernames follow the required format.
- **Data page:** Provides options to view, search, sort and filter data.
- **Dashboard:** Presents data through charts and statistics.
- **Manage page:** Users can add, edit and delete records.
- **Ask AI page:** Provides answers to questions about the dataset.
- **Database:** Stores user accounts and repository data using SQLite.
- **Automated testing:** Uses pytest to check that the main functions work correctly.


## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.14.7 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Validation | Regular expressions (regex) |
| Data | pandas, requests |
| AI | Groq API, OpenAI library |
| Testing | pytest |
| Version control | Git, GitHub |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/AsiaPerrine/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/Scripts/activate   #  windows
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to view, search, sort and filter the data.
3. Open the **Dashboard** page to analyse the data through charts and statistics.
4. Open the **Manage** page to add, edit or delete records.
5. Open the **Ask AI** page to ask questions about the data.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── .streamlit/
│   ├── secrets.toml          # Private API key configuration
│   └── secrets.toml.example  # Example API key configuration
├── app_model/
│   ├── __init__.py           # Package initialisation
│   ├── ai.py                 # AI integration
│   ├── db.py                 # Database connection
│   ├── records.py            # Record management functions
│   ├── schema.py             # Database table definitions
│   ├── session.py            # Login session management
│   └── users.py              # User registration and login
├── DATA/
│   ├── app.db                # SQLite database
│   ├── raw.csv               # GitHub repository data
│   └── users.txt             # Previous user account storage
├── pages/
│   ├── 1_Data.py             # Data viewing, searching and filtering
│   ├── 2_Dashboard.py        # Charts and statistics
│   ├── 3_Manage.py           # Add, edit and delete records
│   └── 4_Ask_AI.py           # AI chat assistant
├── tests/
│   └── test_project.py       # Automated tests
├── .gitignore                # Files excluded from Git
├── auth.py                   # Terminal-based registration and login
├── fetch_data.py             # Retrieves data from the GitHub API
├── load_data.py              # Loads data into the database
├── main.py                   # Streamlit entry point
├── pytest.ini                # Testing configuration
├── README.md                 # Project documentation
└── requirements.txt          # Required Python libraries
```
#need to ask if i can felow order base on my folder or the original temp
## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- SQL queries use **parameterised queries** for user-supplied values to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and prevent access to users who are not logged in.
- Usernames and passwords are validated during registration.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

*If you do not deploy, delete this section and the Live App link above.*

## Author

**Asia Abdallah Perrine** · M01152526 · [AsiaPerrine](https://github.com/AsiaPerrine)
Built for **CST1510**, Middlesex University.

## Acknowledgements


- **Data:** [GitHub REST API ](https://api.github.com/orgs/python/repos)
- **Libraries:** [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/), [requests](https://pypi.org/project/requests/), [OpenAI](https://pypi.org/project/openai/), [pytest](https://docs.pytest.org/)

- **Generative AI:** *state what you used it for, or "Not used"*
