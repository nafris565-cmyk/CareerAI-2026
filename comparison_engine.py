def compare_careers(career_results, selected_careers):
    """Compare selected careers."""

    if not selected_careers:
        return []

    comparison = []

    for career_name in selected_careers:

        matched = next(
            (
                career for career in career_results
                if career["career"] == career_name
            ),
            None
        )

        if matched is None:
            continue

        comparison.append({
            "Career": matched["career"],
            "Field": matched["field"],
            "Match Score": matched["match_score"],
            "Skill Score": matched["skill_score"],
            "Interest Score": matched["interest_score"],
            "Education": matched["education"],
            "Description": matched["description"],
        })

    return comparison


def get_best_match(comparison_results):
    """Return the highest matching career."""

    if not comparison_results:
        return None

    return max(
        comparison_results,
        key=lambda career: career["Match Score"]
    )


def compare_education(comparison_results):
    """Return education requirements for comparison."""

    return [
        {
            "Career": career["Career"],
            "Education": career["Education"]
        }
        for career in comparison_results
    ]