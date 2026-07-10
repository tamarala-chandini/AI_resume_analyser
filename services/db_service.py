import sqlite3
import os
import json
from datetime import datetime

DB_PATH = os.path.join('database', 'resumeai.db')


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    os.makedirs('database', exist_ok=True)
    conn = get_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            upload_date TEXT NOT NULL,
            ats_score INTEGER,
            analysis_json TEXT NOT NULL,
            resume_text TEXT
        )
    ''')
    try:
        conn.execute('ALTER TABLE analyses ADD COLUMN resume_text TEXT')
    except sqlite3.OperationalError:
        pass
    conn.commit()
    conn.close()


def save_analysis(filename, ats_score, analysis_dict, resume_text=""):
    conn = get_connection()
    cursor = conn.execute(
        'INSERT INTO analyses (filename, upload_date, ats_score, analysis_json, resume_text) VALUES (?, ?, ?, ?, ?)',
        (filename, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), ats_score, json.dumps(analysis_dict), resume_text)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def get_all_analyses():
    conn = get_connection()
    rows = conn.execute(
        'SELECT id, filename, upload_date, ats_score FROM analyses ORDER BY id DESC'
    ).fetchall()
    conn.close()
    return rows


def get_analysis_by_id(analysis_id):
    conn = get_connection()
    row = conn.execute('SELECT * FROM analyses WHERE id = ?', (analysis_id,)).fetchone()
    conn.close()
    return row


def get_dashboard_data():
    """Aggregates all analyses into chart-friendly data."""
    conn = get_connection()
    rows = conn.execute(
        'SELECT filename, upload_date, ats_score, analysis_json FROM analyses ORDER BY id ASC'
    ).fetchall()
    conn.close()

    labels, scores = [], []
    skill_counter = {}

    for row in rows:
        labels.append(row['filename'])
        scores.append(row['ats_score'] or 0)
        try:
            analysis = json.loads(row['analysis_json'])
            for skill in analysis.get('missing_skills', []):
                skill_counter[skill] = skill_counter.get(skill, 0) + 1
        except (json.JSONDecodeError, TypeError):
            continue

    top_skills = sorted(skill_counter.items(), key=lambda x: x[1], reverse=True)[:8]

    return {
        "labels": labels,
        "scores": scores,
        "skill_labels": [s[0] for s in top_skills],
        "skill_counts": [s[1] for s in top_skills],
        "total_resumes": len(rows),
        "average_score": round(sum(scores) / len(scores), 1) if scores else 0
    }