import sqlite3
from datetime import datetime

DB_NAME = "mappings.db"

#creates databse
def create_database():
    #Inbuilt db
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS token_mappings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            token TEXT NOT NULL,
            entity_type TEXT NOT NULL,
            original_value TEXT NOT NULL,
            created_at TEXT NOT NULL,

            UNIQUE(session_id, token),
            UNIQUE(session_id, entity_type, original_value)
        )
    """)
    conn.commit()
    conn.close()
#persistes the values
def save_mappings(token_manager, session_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    for token, details in token_manager.token_store.items():
        cursor.execute("""
            INSERT OR IGNORE INTO token_mappings
            (session_id, token, entity_type, original_value, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (session_id,token,details["entity_type"],details["original_value"],datetime.now().isoformat()))
    conn.commit()
    conn.close()

#retrive the values
def get_mappings(session_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT token, entity_type, original_value
        FROM token_mappings
        WHERE session_id = ?
    """, (session_id,))
    records = cursor.fetchall()
    conn.close()
    mappings = {}
    for token, entity_type, original_value in records:
        mappings[token] = {"entity_type": entity_type,"original_value": original_value}
    return mappings
