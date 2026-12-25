import os
import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="AI Chatbot | DATA EXPERT", layout="wide")
require_login()


def find_api_key():
    # checks env variable first then secrets file
    env_key = os.environ.get("AI_API_KEY")
    if env_key:
        return env_key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:
        return None


# lets user pick which data the bot focuses on
picked_sector = st.sidebar.selectbox(
    "Data to ask about",
    ["All", "AI", "Cybersecurity", "IT"],
)

# custom title showing what data the bot is expertised for
st.title(f"This is an AI chatbot expertised for the following data: {picked_sector}")
st.caption(f"Provider: {AI_PROVIDER}")

api_key = find_api_key()
if not api_key:
    st.info(
        "No API key found yet.\n\n"
        "1. Get a free key at console.groq.com (or use OpenAI).\n"
        "2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.\n"
        "3. Paste your key as `AI_API_KEY = \"your-key\"` and restart the app."
    )
    st.stop()

# loads all tasks from sqlite
db_conn = connect_database()
full_table = get_all_records(db_conn)
db_conn.close()

if full_table.empty:
    st.info("No data in database yet. Run python setup_db.py first")
    st.stop()

# filters rows if user picked one sector
if picked_sector != "All":
    chat_df = full_table[full_table["sector"] == picked_sector].copy()
else:
    chat_df = full_table

# keeps chat history inside session state
if "chat" not in st.session_state:
    st.session_state["chat"] = []

for msg in st.session_state["chat"]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_q = st.chat_input(f"Ask a question about {picked_sector} data")
if user_q:
    with st.chat_message("user"):
        st.write(user_q)
    with st.spinner("Thinking..."):
        bot_reply = ask_ai(user_q, chat_df, api_key, st.session_state["chat"])
    with st.chat_message("assistant"):
        st.write(bot_reply)
    st.session_state["chat"] += [
        {"role": "user", "content": user_q},
        {"role": "assistant", "content": bot_reply},
    ]

if st.session_state["chat"] and st.button("Clear chat"):
    st.session_state["chat"] = []
    st.rerun()