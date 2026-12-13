import pandas as pd
from pathlib import Path


# =========================================
# CAREER DATABASE LOCATION
# =========================================

BASE_DIR = Path(__file__).resolve().parent
CAREER_FILE = BASE_DIR / "data" / "careers.csv"


# =========================================
# LOAD CAREER DATABASE
# =========================================

def load_careers():

    if not CAREER_FILE.exists():
        raise FileNotFoundError(
            f"Career database not found: {CAREER_FILE}"
        )

    df = pd.read_csv(CAREER_FILE)

    required_columns = [
        "career",
        "field",
        "description",
        "education",
        "study_path",
        "skills",
        "interests"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing CSV columns: {missing}"
        )

    df = df.fillna("")

    return df


# =========================================
# CONVERT CSV VALUES TO LISTS
# =========================================

def convert_to_list(value):

    if pd.isna(value) or not str(value).strip():
        return []

    return [
        item.strip()
        for item in str(value).split("|")
        if item.strip()
    ]


# =========================================
# CAREER MATCHING ENGINE
# =========================================

def get_career_recommendations(
    skills,
    interests=None,
    education=None
):

    df = load_careers()

    selected_skills = {
        str(skill).strip().lower()
        for skill in (skills or [])
    }

    selected_interests = {
        str(interest).strip().lower()
        for interest in (interests or [])
    }

    results = []

    for _, row in df.iterrows():

        required_skills = convert_to_list(
            row["skills"]
        )

        career_interests = convert_to_list(
            row["interests"]
        )

        career_skills = {
            skill.lower()
            for skill in required_skills
        }

        career_interests_set = {
            interest.lower()
            for interest in career_interests
        }

        matched_skills = (
            selected_skills & career_skills
        )

        missing_skills = (
            career_skills - selected_skills
        )

        matched_interests = (
            selected_interests
            & career_interests_set
        )

        # Skill match percentage
        if career_skills:

            skill_score = (
                len(matched_skills)
                / len(career_skills)
            ) * 70

        else:
            skill_score = 0

        # Interest match percentage
        if career_interests_set:

            interest_score = (
                len(matched_interests)
                / len(career_interests_set)
            ) * 30

        else:
            interest_score = 0

        score = round(
            skill_score + interest_score,
            2
        )

        # Education information
        education_path = str(
            row["education"]
        )

        if education:
            education_text = education_path
        else:
            education_text = education_path

        results.append({

            "career": row["career"],

            "field": row["field"],

            "description": row["description"],

            "education": education_text,

            "study_path": row["study_path"],

            "required_skills": required_skills,

            "matched_skills": sorted(
                matched_skills
            ),

            "missing_skills": sorted(
                missing_skills
            ),

            "matched_interests": sorted(
                matched_interests
            ),

            "score": score

        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results