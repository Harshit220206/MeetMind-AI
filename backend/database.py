import sqlite3
from pathlib import Path

# Database location
DATABASE_PATH = Path(__file__).resolve().parent.parent / "meetmind.db"


# Database Connection
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Initialize Database
def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meetings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            transcript TEXT,
            summary TEXT,
            action_items TEXT,
            decisions TEXT,
            deadlines TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("MeetMind AI Database Initialized Successfully!")


# Save Meeting
def save_meeting(title, transcript, summary):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO meetings (title, transcript, summary)
        VALUES (?, ?, ?)
    """, (title, transcript, summary))

    meeting_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return meeting_id


# Get All Meetings
def get_all_meetings():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM meetings
        ORDER BY created_at DESC
    """)

    meetings = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return meetings


# Get Meeting By ID
def get_meeting_by_id(meeting_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM meetings
        WHERE id = ?
    """, (meeting_id,))

    meeting = cursor.fetchone()

    connection.close()

    return dict(meeting) if meeting else None


# Update Meeting
def update_meeting(meeting_id, title=None, transcript=None, summary=None):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE meetings
        SET title = COALESCE(?, title),
            transcript = COALESCE(?, transcript),
            summary = COALESCE(?, summary)
        WHERE id = ?
    """, (title, transcript, summary, meeting_id))

    updated = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return updated


# Delete Meeting
def delete_meeting(meeting_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM meetings
        WHERE id = ?
    """, (meeting_id,))

    deleted = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return deleted


# Main Execution
if __name__ == "__main__":
    initialize_database()