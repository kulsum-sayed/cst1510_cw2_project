import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.sector_stats import SectorStats
from app_model.session import require_login


def show_sector_page(sector_name):
    # sets tab title and stops if logged out
    st.set_page_config(page_title=f"{sector_name} | DATA EXPERT", layout="wide")
    require_login()

    st.title(f"{sector_name} Overview")

    # opens db reads rows then closes
    db_conn = connect_database()
    full_table = get_all_records(db_conn)
    db_conn.close()

    stats = SectorStats(full_table, sector_name)

    if stats.rows.empty:
        st.info("No tasks found for this sector")
        st.stop()

    # sidebar filters for status and min priority
    status_list = ["All"] + sorted(
        stats.rows["status"].dropna().unique()
    )
    picked_status = st.sidebar.selectbox("Status", status_list)
    min_score = st.sidebar.slider("Min priority score", 1, 10, 1)

    stats.filter_tasks(picked_status, min_score)

    if stats.rows.empty:
        st.warning("No tasks match these filters")
        st.stop()

    # headline numbers
    col1, col2, col3 = st.columns(3)
    col1.metric("Tasks", stats.total_items())
    col2.metric("Avg priority", stats.avg_priority())
    col3.metric("Total hours", stats.total_hours())

    st.subheader("Top tasks by priority score")
    top_df = stats.top_tasks()
    st.bar_chart(top_df.set_index("title")["priority_score"])

    st.subheader("Task list")
    st.dataframe(stats.rows, hide_index=True, width="stretch")