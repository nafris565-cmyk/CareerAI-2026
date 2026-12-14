import pandas as pd
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "careers.csv"


def load_careers():
    """Load career information from CSV."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Career dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    required_columns = [
        "career",
        "field",
        "description",
        "education",
        "study_path",
        "skills",
        "interests",
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns in careers.csv: {missing}"
        )

    return df.fillna("")


def split_values(value):
    """Convert pipe-separated CSV values into a list."""
    if not value:
        return []

    return [
        item.strip().lower()
        for item in str(value).split("|")
        if item.strip()
    ]


def calculate_career_match(
    student_skills,
    student_interests
):
    """Calculate rule-based career matching scores."""

    careers = load_careers()

    student_skills = {
        str(skill).strip().lower()
        for skill in student_skills
        if str(skill).strip()
    }

    student_interests = {
        str(item).strip().lower()
        for item in student_interests
        if str(item).strip()
    }

    results = []

    for _, career in careers.iterrows():

        required_skills = set(
            split_values(career["skills"])
        )

        required_interests = set(
            split_values(career["interests"])
        )

        skill_score = (
            len(student_skills & required_skills)
            / len(required_skills) * 100
            if required_skills else 0
        )

        interest_score = (
            len(student_interests & required_interests)
            / len(required_interests) * 100
            if required_interests else 0
        )

        match_score = (
            skill_score * 0.70
            + interest_score * 0.30
        )

        results.append({
            "career": career["career"],
            "field": career["field"],
            "description": career["description"],
            "education": career["education"],
            "study_path": career["study_path"],
            "skills": career["skills"],
            "interests": career["interests"],
            "skill_score": round(skill_score, 2),
            "interest_score": round(interest_score, 2),
            "match_score": round(match_score, 2),
        })

    results.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return results


def get_all_careers():
    """Return all available careers."""
    return load_careers()


def get_career_names():
    """Return career names."""
    careers = load_careers()
    return careers["career"].tolist()


def get_career_details(career_name):
    """Find a career using its name."""

    careers = load_careers()

    matched = careers[
        careers["career"].astype(str).str.lower()
        == str(career_name).strip().lower()
    ]

    if matched.empty:
        return None

    return matched.iloc[0].to_dict()