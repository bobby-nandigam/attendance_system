import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from db import collection
import os

def visualize_productivity(date_str):
    records = list(collection.find({"date": date_str}, {"_id": 0}))
    if not records:
        print(f"No data for {date_str}")
        return None

    df = pd.DataFrame(records)

    def calc_hours(row):
        try:
            if row["login_time"] and row["logout_time"]:
                in_time = datetime.strptime(str(row["login_time"]), "%H:%M:%S")
                out_time = datetime.strptime(str(row["logout_time"]), "%H:%M:%S")
                return (out_time - in_time).seconds / 3600
        except Exception:
            return 0
        return 0

    df["Hours Worked"] = df.apply(calc_hours, axis=1)
    df = df[df["Hours Worked"] > 0]

    if df.empty:
        print(f"No valid worked hours for {date_str}")
        return None

    # Ensure folder exists
    os.makedirs("reports", exist_ok=True)

    chart_path = f"reports/{date_str}_chart.png"

    plt.figure(figsize=(10, 5))
    plt.bar(df["name"], df["Hours Worked"], color="skyblue")
    plt.ylabel("Hours Worked")
    plt.title(f"Productivity Chart - {date_str}")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(chart_path)   # ✅ Save instead of show
    plt.close()

    return chart_path
