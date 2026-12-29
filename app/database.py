
import sqlite3
from pathlib import Path
from datetime import datetime

# Database file location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "diabetes_history.db"


def create_table():
    """Create predictions table if it does not exist."""

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pregnancies INTEGER,
            glucose REAL,
            blood_pressure REAL,
            skin_thickness REAL,
            insulin REAL,
            bmi REAL,
            diabetes_pedigree REAL,
            age INTEGER,
            prediction INTEGER,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_prediction(patient_data, prediction):
    """Save patient measurements and prediction."""

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions (
            pregnancies, glucose, blood_pressure,
            skin_thickness, insulin, bmi,
            diabetes_pedigree, age, prediction, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        patient_data["Pregnancies"],
        patient_data["Glucose"],
        patient_data["BloodPressure"],
        patient_data["SkinThickness"],
        patient_data["Insulin"],
        patient_data["BMI"],
        patient_data["DiabetesPedigreeFunction"],
        patient_data["Age"],
        prediction,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_prediction_history():
    """Retrieve previously saved predictions."""

    conn = sqlite3.connect(DB_PATH)

    history = conn.execute("""
        SELECT * FROM predictions
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return history
