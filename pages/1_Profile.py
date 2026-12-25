import streamlit as st

from app_model.db import connect_database
from app_model.session import log_out, require_login
from app_model.users import get_user

# sets tab title and stops if user not logged in
st.set_page_config(page_title="Profile | DATA EXPERT", layout="wide")
require_login()

st.title("My Profile")

# grabs logged in username from session
active_name = st.session_state["username"]

# opens db gets user row then closes
db_conn = connect_database()
user_row = get_user(db_conn, active_name)
db_conn.close()

if user_row is None:
    st.error("User account not found")
    st.stop()

# shows basic account details
c1, c2 = st.columns(2)
c1.metric("Username", user_row[1])
c2.metric("Role", user_row[3])

st.caption("Your password is stored safely as a bcrypt hash")

if st.button("Log out"):
    log_out()
    st.rerun()