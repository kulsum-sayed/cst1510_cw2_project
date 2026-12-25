class SectorStats:

    def __init__(self, table, sector_name):
        # keeps only rows for the chosen sector
        self.sector_name = sector_name
        self.rows = table[table["sector"] == sector_name].copy()

    def total_items(self):
        # counts how many tasks are in this sector
        return len(self.rows)

    def avg_priority(self):
        # gets average priority score rounded to 2 decimal places
        if self.rows.empty:
            return 0
        return round(self.rows["priority_score"].mean(), 2)

    def total_hours(self):
        # adds up all hours taken for this sector
        if self.rows.empty:
            return 0
        return int(self.rows["hours_taken"].sum())

    def top_tasks(self):
        # puts highest priority tasks at the top
        return self.rows.sort_values(
            "priority_score", ascending=False
        ).head(10)

    def filter_tasks(self, picked_status, min_score):
        # filters by status if user did not pick All
        if picked_status != "All":
            self.rows = self.rows[
                self.rows["status"] == picked_status
            ]

        # keeps only tasks with priority score equal or higher
        self.rows = self.rows[
            self.rows["priority_score"] >= min_score
        ]