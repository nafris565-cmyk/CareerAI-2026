import pandas as pd

# Dataset location
DATA_PATH = "data/careers.csv"


def get_career_recommendations(student_skills):

    # Step 1: Read career dataset
    data = pd.read_csv(DATA_PATH)

    # Step 2: Normalize student skills
    student_skills = {
        skill.strip().lower()
        for skill in student_skills
    }

    results = []

    # Step 3: Analyze every career
    for _, career in data.iterrows():

        # Get required skills
        required_skills = {
            skill.strip().lower()
            for skill in career["skills"].split(",")
        }

        # Step 4: Find matching skills
        matched = student_skills.intersection(
            required_skills
        )

        # Step 5: Find missing skills
        missing = required_skills.difference(
            student_skills
        )

        # Step 6: Calculate matching percentage
        score = (
            len(matched) / len(required_skills)
        ) * 100

        # Step 7: Store recommendation
        results.append({

            "career": career["career"],

            "field": career["field"],

            "description": career["description"],

            "score": round(score, 2),

            "matched_skills": sorted(matched),

            "missing_skills": sorted(missing),

            "study_path": career["study_path"]

        })

    # Step 8: Sort highest matching careers first
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Step 9: Return top 5 careers
    return results[:5]