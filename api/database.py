import sqlite3
import json
from datetime import datetime
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "predictions.db")

def init_db():
    """Crea la base de datos si no existe."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            labels TEXT,
            scores TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_prediction(filename: str, labels: list, scores: list):
    """Guarda una predicción en la base de datos."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO predictions (filename, labels, scores, created_at)
        VALUES (?, ?, ?, ?)
    """, (filename, json.dumps(labels), json.dumps(scores), datetime.now().isoformat()))
    conn.commit()
    conn.close()

def get_predictions(limit: int = 10):
    """Obtiene las predicciones más recientes."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT filename, labels, scores, created_at
        FROM predictions
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()

    # Parsear JSON de labels y scores
    result = []
    for r in rows:
        result.append({
            "filename": r[0],
            "labels": json.loads(r[1]),
            "scores": json.loads(r[2]),
            "created_at": r[3]
        })
    return result
