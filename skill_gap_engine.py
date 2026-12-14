def calculate_skill_gap(
    selected_skills,
    required_skills
):
    """Identify existing and missing skills."""

    selected = {
        str(skill).strip().lower()
        for skill in selected_skills
        if str(skill).strip()
    }

    required = {
        str(skill).strip().lower()
        for skill in required_skills
        if str(skill).strip()
    }

    matched_skills = sorted(selected & required)
    missing_skills = sorted(required - selected)

    extra_skills = sorted(selected - required)

    total_required = len(required)

    completion = (
        len(matched_skills) / total_required * 100
        if total_required else 0
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "completion_percentage": round(completion, 2),
        "total_required": total_required,
        "total_matched": len(matched_skills),
        "total_missing": len(missing_skills),
    }


def get_skill_recommendations(missing_skills):
    """Create learning recommendations."""

    recommendations = []

    for skill in missing_skills:
        recommendations.append({
            "skill": skill,
            "priority": "High",
            "action": (
                f"Start learning {skill} through beginner "
                "lessons and practical exercises."
            )
        })

    return recommendations