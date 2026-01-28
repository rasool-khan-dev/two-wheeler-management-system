import sqlite3
from models.user_model import get_db_connection

def create_services_table():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_number TEXT NOT NULL,
            customer_name TEXT NOT NULL,
            service_type TEXT NOT NULL,
            status TEXT NOT NULL,
            assigned_to TEXT,
            cost REAL,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()

def get_frequent_vehicles(threshold=3):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT vehicle_number, COUNT(*) as service_count
        FROM services
        GROUP BY vehicle_number
        HAVING service_count >= ?
    """, (threshold,))

    data = cursor.fetchall()
    conn.close()
    return data

def get_mechanic_load():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT assigned_to, COUNT(*) as load
        FROM services
        WHERE assigned_to IS NOT NULL
        AND status IN ('Pending', 'In Progress')
        GROUP BY assigned_to
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows
