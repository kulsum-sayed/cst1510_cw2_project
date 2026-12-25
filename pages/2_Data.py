import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Data | DATA EXPERT", layout="wide")
require_login()

st.title("All Tasks Data")
db_conn = connect_database()

try:
    full_table = get_all_records(db_conn)
except Exception:
    st.info("No data in database yet. Run python setup_db.py first")
    db_conn.close()
    st.stop()

# hides internal row_id column
clean_table = full_table.drop(columns=["row_id"], errors="ignore")

# one simple row of filters
c1, c2, c3 = st.columns(3)
find_text = c1.text_input("Search task or owner")
pick_sector = c2.selectbox("Sector", ["All", "AI", "Cybersecurity", "IT"])
pick_status = c3.selectbox("Status", ["All", "Open", "In Progress", "Done"])

# applies filters
if find_text:
    word = find_text.lower()
    mask = (
        clean_table["title"].str.lower().str.contains(word, na=False)
        | clean_table["owner"].str.lower().str.contains(word, na=False)
        | clean_table["item_id"].str.lower().str.contains(word, na=False)
    )
    clean_table = clean_table[mask]

if pick_sector != "All":
    clean_table = clean_table[clean_table["sector"] == pick_sector]

if pick_status != "All":
    clean_table = clean_table[clean_table["status"] == pick_status]

total_saved = count_records(db_conn)
st.caption(f"Showing {len(clean_table)} of {total_saved} tasks (click any column header to sort)")

if clean_table.empty:
    st.warning("No matching tasks found")
else:
    st.dataframe(clean_table, hide_index=True, width="stretch")

db_conn.close()