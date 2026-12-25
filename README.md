<div align="center">

# DATA EXPERT

**Track, filter, and ask AI questions about tasks across AI, Cybersecurity, and IT.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)]([https://streamlit.io/](https://cst1510-cw2-my.streamlit.app/))
[Demo Video](https://link-to-video)
</div>

---

## About

DATA EXPERT is a multi-page Streamlit web app for tracking and comparing tasks across three technical sectors: **AI**, **Cybersecurity**, and **IT**. It helps users monitor task status, priority scores, and hours spent in one place, backed by a SQLite database and an AI chatbot that answers questions about the selected sector's data.

## The Data

The app uses a custom **45-row CSV dataset** (`DATA/data_expert.csv`) with **15 tasks per sector** (`AI`, `Cybersecurity`, and `IT`). Each row includes:

| Column | Description |
|---|---|
| `item_id` | Unique task ID (e.g. `AI-101`, `CYB-201`, `IT-301`) |
| `title` | Short name of the task |
| `sector` | `AI`, `Cybersecurity`, or `IT` |
| `owner` | Person assigned to the task |
| `status` | `Open`, `In Progress`, or `Done` |
| `priority_score` | Whole number from 1 to 10 |
| `hours_taken` | Total hours spent on the task |
| `updated_date` | Last updated date (`YYYY-MM-DD`) |

## How It Works (Summary)

### 1. Data Loading & Processing
* `setup_db.py` finds the `DATA/` folder, opens the SQLite database (`DATA/app.db`), creates the `users` table if missing, and loads all 45 rows from `DATA/data_expert.csv` into the `records` table.
* `main.py` also checks the database on startup via `ensure_records_table()` so the app auto-loads data if the table is missing.
* `app_model/task_check.py` (`TaskCheck`) validates task rows before saving (checks non-empty ID/title, valid sector/status, `priority_score` between 1–10, and `hours_taken >= 0`).

### 2. SQLite & CRUD Operations
* `app_model/db.py` and `app_model/schema.py` manage the SQLite connection and table setup.
* `app_model/records.py` handles database CRUD (Create, Read, Update, Delete) and record counting using parameterised SQL queries to prevent SQL injection.
* `app_model/users.py` handles user registration and login, storing passwords securely as **bcrypt** hashes.

### 3. Pandas Analytics & Filtering
* **All Tasks (`pages/2_Data.py`):** Reads the full table into a pandas DataFrame, drops the internal `row_id` column, and lets users search across `title`, `owner`, and `item_id` or filter by `sector` and `status` in one clean row. Clicking any column header sorts the table.
* **Sector Dashboards (`app_model/sector_stats.py` + `app_model/sector_view.py`):** Uses the `SectorStats` class to slice the DataFrame by sector (`AI`, `Cybersecurity`, or `IT`), filter by `status` and minimum `priority_score`, calculate summary metrics (total tasks, average priority, total hours), and sort the top 10 tasks by `priority_score` for the bar chart.

### 4. AI Chatbot
* `pages/6_AI_Chatbot.py` lets users pick which dataset (`All`, `AI`, `Cybersecurity`, or `IT`) to focus on, filters the DataFrame to match, and sends the question plus a data summary to `app_model/ai.py` while keeping chat history in `st.session_state["chat"]`.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords and clear password rules (8+ characters, 1 capital letter, 1 special character)
- **Profile page** – displays the logged-in user's username and role
- **Data page** – search across task/owner/ID, filter by sector and status, and click column headers to sort
- **Sector dashboards** – dedicated **AI**, **Cybersecurity**, and **IT** pages reusing `sector_view.py` with status/priority filters, metric cards, bar charts, and task tables
- **AI Chatbot** – sector-aware chatbot powered by Groq API (or OpenAI)
- **Custom theme** – light Blue (`#c4dae8`), Butter (`#feefb8`), and Chocopie (`#432f2e`) palette

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11+ |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas |
| AI | Groq API (or OpenAI) |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/kulsum-sayed/cst1510_cw2_project.git
cd cst1510_cw2_project
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python setup_db.py                 # load data_expert.csv into SQLite
streamlit run main.py
```
## Author

**Kulsum Sayed** · [GitHub](https://github.com/kulsum-sayed)
BSc Honours in Artificial Intelligence and Data Science, Middlesex University Dubai (CST1510).

## Acknowledgements

- **Data:** Custom 45-row dataset (`DATA/data_expert.csv`) covering AI, Cybersecurity, and IT tasks.
- **Libraries & Tools:** [Streamlit](https://docs.streamlit.io/), [pandas](https://pandas.pydata.org/), [bcrypt](https://pypi.org/project/bcrypt/), [SQLite](https://www.sqlite.org/), and [requests](https://docs.python-requests.org/en/latest/).
- **AI Chatbot API:** Powered by the [Groq API](https://console.groq.com/), with API keys kept safely in `.streamlit/secrets.toml` (`AI_API_KEY`).
- **Generative AI Assistance:** AI tools were used for guidance, code explanations, debugging, theme styling, and documentation support while building this project.
