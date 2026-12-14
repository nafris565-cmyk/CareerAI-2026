import sqlite3
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_FILE = DATABASE_DIR / "careerai.db"


def get_connection():
    """Create a database connection."""

    DATABASE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_FILE)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """Create required database tables."""

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                career TEXT NOT NULL,
                milestone TEXT NOT NULL,
                completed INTEGER DEFAULT 0,
                updated_at TEXT NOT NULL,
                UNIQUE(student_name, career, milestone)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS activity_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                activity TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()


def add_milestone(
    student_name,
    career,
    milestone
):
    """Add a new learning milestone."""

    initialize_database()

    with get_connection() as connection:

        connection.execute("""
            INSERT OR IGNORE INTO progress (
                student_name,
                career,
                milestone,
                completed,
                updated_at
            )
            VALUES (?, ?, ?, 0, ?)
        """, (
            student_name,
            career,
            milestone,
            datetime.now().isoformat()
        ))

        connection.commit()


def update_milestone(
    student_name,
    career,
    milestone,
    completed
):
    """Update milestone completion status."""

    initialize_database()

    with get_connection() as connection:

        connection.execute("""
            UPDATE progress
            SET completed = ?,
                updated_at = ?
            WHERE student_name = ?
              AND career = ?
              AND milestone = ?
        """, (
            int(bool(completed)),
            datetime.now().isoformat(),
            student_name,
            career,
            milestone
        ))

        connection.commit()


def get_student_progress(student_name):
    """Get all progress records for a student."""

    initialize_database()

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT *
            FROM progress
            WHERE student_name = ?
            ORDER BY id DESC
        """, (student_name,)).fetchall()

    return [dict(row) for row in rows]


def get_progress_summary(student_name):
    """Calculate student progress statistics."""

    records = get_student_progress(student_name)

    total = len(records)

    completed = sum(
        record["completed"]
        for record in records
    )

    percentage = (
        completed / total * 100
        if total else 0
    )

    return {
        "total_milestones": total,
        "completed_milestones": completed,
        "pending_milestones": total - completed,
        "completion_percentage": round(percentage, 2)
    }


def log_activity(student_name, activity):
    """Save student activity."""

    initialize_database()

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO activity_log (
                student_name,
                activity,
                created_at
            )
            VALUES (?, ?, ?)
        """, (
            student_name,
            activity,
            datetime.now().isoformat()
        ))

        connection.commit()


def get_activity_history(student_name):
    """Retrieve student activity history."""

    initialize_database()

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT *
            FROM activity_log
            WHERE student_name = ?
            ORDER BY id DESC
        """, (student_name,)).fetchall()

    return [dict(row) for row in rows]