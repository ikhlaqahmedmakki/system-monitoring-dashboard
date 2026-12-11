import os
import sqlite3
from datetime import datetime
import psutil

DB_PATH = os.path.join("db", "metrics.db")

def init_db():
    os.makedirs("db", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS system_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu_usage REAL,
            memory_usage REAL,
            disk_usage REAL
        )
    """)
    conn.commit()
    conn.close()

def collect_and_store():
    try:
        init_db()
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO system_stats (timestamp, cpu_usage, memory_usage, disk_usage) VALUES (?, ?, ?, ?)",
            (timestamp, cpu, memory, disk)
        )
        conn.commit()
        conn.close()
        print(f"[{timestamp}] Collected - CPU: {cpu}%, Memory: {memory}%, Disk: {disk}%")
    except Exception as e:
        print(f"Error collecting metrics: {e}")

if __name__ == "__main__":
    collect_and_store()
