from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file

# path to data folder
data_dir = Path(__file__).parent / "DATA"


if __name__ == "__main__":
    # opens sqlite db conn
    db_conn = connect_database()
    # makes users table if not there
    create_user_table(db_conn)

    # csv file we want to load
    expert_csv = data_dir / "data_expert.csv"
    if expert_csv.exists():
        # puts csv rows into records table
        load_csv(db_conn, expert_csv)
        total_rows = count_records(db_conn)
        print(f"Loaded {total_rows} rows into records table")
    else:
        print("DATA/data_expert.csv not found")

    # moves old users from users.txt into users table
    old_users = data_dir / "users.txt"
    moved_count = migrate_users_file(db_conn, old_users)
    print(f"Moved {moved_count} user(s) into users table")

    # closes db conn
    db_conn.close()