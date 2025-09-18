import sqlite3
import os

DB_FILE = "test_generator.db"

def get_connection():
    return sqlite3.connect(DB_FILE)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Drop old tables if schema has changed
    cursor.execute("DROP TABLE IF EXISTS resumes")
    cursor.execute("DROP TABLE IF EXISTS questions")
    cursor.execute("DROP TABLE IF EXISTS results")

    # Recreate fresh tables
    cursor.execute("""
        CREATE TABLE resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            text TEXT,
            job_description TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_id INTEGER,
            role TEXT,
            skills TEXT,
            questions TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_id INTEGER,
            answers TEXT,
            feedback TEXT
        )
    """)

    conn.commit()
    conn.close()

def insert_resume(filename, text, job_description):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO resumes (filename, text, job_description) VALUES (?, ?, ?)",
        (filename, text, job_description)
    )
    conn.commit()
    resume_id = cursor.lastrowid
    conn.close()
    return resume_id

def get_latest_resume(resume_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM resumes WHERE id = ?", (resume_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "filename": row[1], "text": row[2], "job_description": row[3]}
    return None

def insert_questions(resume_id, role, skills, questions):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO questions (resume_id, role, skills, questions) VALUES (?, ?, ?, ?)",
        (resume_id, role, skills, questions)
    )
    conn.commit()
    conn.close()

def insert_results(resume_id, answers, feedback):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO results (resume_id, answers, feedback) VALUES (?, ?, ?)",
        (resume_id, answers, feedback)
    )
    conn.commit()
    conn.close()

# Initialize DB when this file is imported
init_db()
