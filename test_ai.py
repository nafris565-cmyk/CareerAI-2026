from ai_engine import generate_ai_guidance

sample_recommendations = [
    {
        "career": "AI Engineer",
        "field": "Technology",
        "score": 75,
        "matched_skills": ["Python", "Mathematics"],
        "missing_skills": ["Machine Learning"],
        "study_path": "Artificial Intelligence"
    }
]

try:

    result = generate_ai_guidance(
        education="Advanced Level",
        interests=["Technology", "Mathematics"],
        skills=["Python", "Mathematics"],
        recommendations=sample_recommendations
    )

    print("\nCAREERAI GEMINI RESPONSE\n")
    print(result)

except Exception as error:

    print("Test failed:", error)