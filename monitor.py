"""Server Health Monitor: checks CPU, memory and disk, saves results, raises alerts."""
import os
import shutil
import sqlite3
import time
from datetime import datetime

import psutil

LIMIT = float(os.getenv("LIMIT", "80"))        # alert above this percentage
INTERVAL = int(os.getenv("INTERVAL", "5"))     # seconds between checks
DB = os.getenv("DB", "data/health.db")


def read_metrics():
    disk = shutil.disk_usage("/")
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": round(disk.used / disk.total * 100, 1),
    }


def find_alerts(metrics, limit=LIMIT):
    return [name for name, value in metrics.items() if value > limit]


def main():
    os.makedirs(os.path.dirname(DB) or ".", exist_ok=True)
    db = sqlite3.connect(DB)
    db.execute("CREATE TABLE IF NOT EXISTS health "
               "(time TEXT, cpu REAL, memory REAL, disk REAL, status TEXT)")
    while True:
        m = read_metrics()
        alerts = find_alerts(m)
        status = "ALERT: " + ", ".join(alerts) if alerts else "OK"
        now = datetime.now().isoformat(timespec="seconds")
        db.execute("INSERT INTO health VALUES (?, ?, ?, ?, ?)",
                   (now, m["cpu"], m["memory"], m["disk"], status))
        db.commit()
        print(now, m, status, flush=True)
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
