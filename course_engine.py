import pandas as pd
from pathlib import Path


COURSE_FILE = Path(__file__).parent / "data" / "courses.csv"


def load_courses():
    """Load course information from CSV."""

    if not COURSE_FILE.exists():
        raise FileNotFoundError(
            f"Course dataset not found: {COURSE_FILE}"
        )

    df = pd.read_csv(COURSE_FILE)

    required_columns = [
        "course_name",
        "field",
        "skill",
        "platform",
        "url",
        "level"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns in courses.csv: {missing}"
        )

    return df.fillna("")


def recommend_courses(
    career_field,
    missing_skills=None
):
    """Recommend courses based on career field and skill gaps."""

    courses = load_courses()

    missing_skills = {
        str(skill).strip().lower()
        for skill in (missing_skills or [])
    }

    courses["field_match"] = (
        courses["field"].astype(str).str.lower()
        == str(career_field).strip().lower()
    )

    courses["skill_match"] = (
        courses["skill"].astype(str).str.lower()
        .isin(missing_skills)
    )

    courses["recommendation_score"] = (
        courses["field_match"].astype(int) * 2
        + courses["skill_match"].astype(int) * 3
    )

    results = courses[
        courses["recommendation_score"] > 0
    ].sort_values(
        by="recommendation_score",
        ascending=False
    )

    return results.drop(
        columns=["field_match", "skill_match"]
    ).to_dict(orient="records")


def get_all_courses():
    """Return all available courses."""

    return load_courses().to_dict(orient="records")