import os
import hmac
from dotenv import load_dotenv

from progress_engine import get_connection, initialize_database

load_dotenv()


def verify_admin_password(password):
    """Verify the admin password securely."""

    admin_password = os.getenv("ADMIN_PASSWORD")

    if not admin_password:
        return False

    if not password:
        return False

    return hmac.compare_digest(
        str(password),
        str(admin_password)
    )


def get_admin_statistics():
    """Retrieve platform progress statistics."""

    initialize_database()

    with get_connection() as connection:

        total_students = connection.execute("""
            SELECT COUNT(DISTINCT student_name)
            FROM progress
        """).fetchone()[0]

        total_milestones = connection.execute("""
            SELECT COUNT(*)
            FROM progress
        """).fetchone()[0]

        completed_milestones = connection.execute("""
            SELECT COUNT(*)
            FROM progress
            WHERE completed = 1
        """).fetchone()[0]

        total_activities = connection.execute("""
            SELECT COUNT(*)
            FROM activity_log
        """).fetchone()[0]

    return {
        "total_students": total_students,
        "total_milestones": total_milestones,
        "completed_milestones": completed_milestones,
        "pending_milestones": (
            total_milestones - completed_milestones
        ),
        "total_activities": total_activities
    }


def get_student_records():
    """Get student progress records."""

    initialize_database()

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT
                student_name,
                career,
                COUNT(*) AS total_milestones,
                SUM(completed) AS completed_milestones
            FROM progress
            GROUP BY student_name, career
            ORDER BY student_name
        """).fetchall()

    return [dict(row) for row in rows]