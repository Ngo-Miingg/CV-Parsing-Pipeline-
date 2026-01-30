# pipeline/db_manager.py
import sqlite3
import json
from datetime import datetime

def init_db(db_path="resumes.db"):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS resumes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        original_text TEXT,
        masked_text TEXT,
        parsed_json TEXT,
        timestamp TEXT
    )""")
    # Bảng chi tiết (normalized)
    c.execute("""CREATE TABLE IF NOT EXISTS skills (
        id INTEGER PRIMARY KEY, resume_id INTEGER, skill TEXT,
        FOREIGN KEY(resume_id) REFERENCES resumes(id)
    )""")
    # Tương tự cho experience & education (các cột riêng biệt)
    conn.commit()
    return conn

def store_resume(conn, filename, orig, masked, parsed_dict):
    ts = datetime.now().isoformat()
    c = conn.cursor()
    c.execute("INSERT INTO resumes (filename, original_text, masked_text, parsed_json, timestamp) VALUES (?,?,?,?,?)",
              (filename, orig, masked, json.dumps(parsed_dict), ts))
    resume_id = c.lastrowid
    # Insert chi tiết vào skills/experience/education tables
    conn.commit()
    return resume_id