import sqlite3
from datetime import datetime


# ============================================================
# DATABASE
# ============================================================

DB_NAME = "intelligence_memory.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


# ============================================================
# INITIALIZE DATABASE
# ============================================================

def initialize_memory():

    connection = get_connection()
    cursor = connection.cursor()

    # Previous intelligence scans
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            topic TEXT,

            competitors TEXT,

            summary TEXT,

            threats TEXT,

            opportunities TEXT,

            recommendations TEXT

        )
    """)

    # Conversation memory
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            question TEXT,

            answer TEXT

        )
    """)

    connection.commit()
    connection.close()


# ============================================================
# SAVE INTELLIGENCE SCAN
# ============================================================

def save_scan(
    topic,
    competitors,
    summary,
    threats,
    opportunities,
    recommendations
):

    connection = get_connection()
    cursor = connection.cursor()

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
        INSERT INTO scans (
            timestamp,
            topic,
            competitors,
            summary,
            threats,
            opportunities,
            recommendations
        )

        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (

        timestamp,

        topic,

        ", ".join(competitors),

        summary,

        threats,

        opportunities,

        recommendations
    ))

    connection.commit()
    connection.close()


# ============================================================
# GET PREVIOUS SCANS
# ============================================================

def get_previous_scans(limit=10):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            timestamp,
            topic,
            competitors,
            summary,
            threats,
            opportunities,
            recommendations

        FROM scans

        ORDER BY id DESC

        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    connection.close()

    return rows


# ============================================================
# SAVE CONVERSATION
# ============================================================

def save_conversation(
    question,
    answer
):

    connection = get_connection()
    cursor = connection.cursor()

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
        INSERT INTO conversations (
            timestamp,
            question,
            answer
        )

        VALUES (?, ?, ?)
    """, (

        timestamp,

        question,

        answer
    ))

    connection.commit()
    connection.close()


# ============================================================
# GET CONVERSATION MEMORY
# ============================================================

def get_conversation_history(limit=10):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            timestamp,
            question,
            answer

        FROM conversations

        ORDER BY id DESC

        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    connection.close()

    return rows
