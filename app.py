import os
import sqlite3
from flask import Flask, jsonify, render_template

app = Flask(__name__)
DB_PATH = os.path.join("db", "metrics.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/metrics")
def api_metrics():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, timestamp, cpu_usage, memory_usage, disk_usage FROM system_stats ORDER BY id DESC LIMIT 20")
    rows = cursor.fetchall()
    conn.close()
    
    metrics = []
    for row in reversed(rows):
        metrics.append({
            "id": row["id"],
            "timestamp": row["timestamp"],
            "cpu_usage": row["cpu_usage"],
            "memory_usage": row["memory_usage"],
            "disk_usage": row["disk_usage"]
        })
    return jsonify(metrics)

if __name__ == "__main__":
    os.makedirs("db", exist_ok=True)
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS system_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            cpu_usage REAL,
            memory_usage REAL,
            disk_usage REAL
        )
    """)
    conn.commit()
    conn.close()
    app.run(debug=True, port=5000)
