from pathlib import Path
import streamlit as st

from app_model.db import connect_database
from app_model.records import ensure_records_table, get_all_records
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

# sets browser tab title and wide layout
st.set_page_config(page_title="DATA EXPERT", layout="wide")
init_session()

# opens sqlite db and makes sure users table is there
db_conn = connect_database()
create_user_table(db_conn)

# points to our new simple csv file
expert_csv = Path(__file__).parent / "DATA" / "data_expert.csv"

try:
    # loads csv into sqlite if records table is missing
    ensure_records_table(db_conn, expert_csv)
except FileNotFoundError:
    db_conn.close()
    st.error("DATA/data_expert.csv not found")
    st.stop()

st.title("DATA EXPERT")
st.write("Track and compare tasks across AI Cybersecurity and IT")

if st.session_state["logged_in"]:
    st.success(f"Logged in as {st.session_state['username']}")
    st.subheader("Pick a sector")

    full_table = get_all_records(db_conn)
    sector_counts = full_table["sector"].value_counts()

    c1, c2, c3 = st.columns(3)
    c1.metric("AI tasks", int(sector_counts.get("AI", 0)))
    c2.metric("Cybersecurity tasks", int(sector_counts.get("Cybersecurity", 0)))
    c3.metric("IT tasks", int(sector_counts.get("IT", 0)))

    # links match our new sidebar order
    c1.page_link("pages/3_AI.py", label="Open AI")
    c2.page_link("pages/4_Cybersecurity.py", label="Open Cybersecurity")
    c3.page_link("pages/5_IT.py", label="Open IT")

    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    tab_in, tab_reg = st.tabs(["Log in", "Register"])

    with tab_in:
        with st.form("login_box"):
            user_input = st.text_input("Username")
            pw_input = st.text_input("Password", type="password")
            go_login = st.form_submit_button("Log in")
        if go_login:
            ok, msg = login_user(db_conn, user_input, pw_input)
            if ok:
                user_row = get_user(db_conn, user_input.strip())
                # saves username and role in session state
                log_in(user_row[1], user_row[3])
                st.rerun()
            else:
                st.error(msg)

    with tab_reg:
        with st.form("reg_box"):
            new_user = st.text_input("Choose a username")
            new_pw = st.text_input("Choose a password", type="password")
            confirm_pw = st.text_input("Confirm password", type="password")
            # simple rules shown right under password box
            st.caption("Password needs at least 8 characters")
            st.caption("Add at least 1 capital letter")
            st.caption("Add at least 1 special character eg ! @ # $")
            go_reg = st.form_submit_button("Register")
        if go_reg:
            if new_pw != confirm_pw:
                st.error("Passwords do not match")
            else:
                ok, msg = register_user(db_conn, new_user, new_pw)
                if ok:
                    st.success(msg)
                else:
                    st.error(msg)

# closes db conn
db_conn.close()