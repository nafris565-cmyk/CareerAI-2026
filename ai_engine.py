import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()


def generate_ai_guidance(
    education,
    interests,
    skills,
    recommendations
):

    # Get API key from .env
    api_key = os.getenv("GEMINI_API_KEY")

    # Get model name from .env
    model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.8-flash"
    )

    # Check API key
    if not api_key:
        raise ValueError(
            "Gemini API key is not configured."
        )

    # Create Gemini client
    client = genai.Client(api_key=api_key)

    # Prepare career information
    career_information = ""

    for item in recommendations:

        career_information += (
            f"\nCareer: {item['career']}"
            f"\nField: {item['field']}"
            f"\nMatching Score: {item['score']}%"
            f"\nMatched Skills: {item['matched_skills']}"
            f"\nMissing Skills: {item['missing_skills']}"
            f"\nStudy Path: {item['study_path']}\n"
        )

    # Prepare AI prompt
    prompt = f"""
    You are CareerAI, an educational career
    guidance assistant.

    Analyze this student profile.

    Education:
    {education}

    Interests:
    {interests}

    Current Skills:
    {skills}

    Career Matching Results:
    {career_information}

    Provide the following sections:

    1. Student Profile Analysis
    2. Top Career Recommendations
    3. Explanation of Each Career
    4. Skills the Student Should Improve
    5. Beginner-Friendly Learning Roadmap
    6. Suggested Educational Subjects
    7. Three Practical Beginner Projects

    Use clear and simple English.

    Important instructions:
    - Be supportive and realistic.
    - Do not guarantee employment.
    - Do not treat matching scores as success probabilities.
    - Do not invent qualifications or job statistics.
    - Explain that career choices should also consider
      personal interests and educational requirements.
    """

    # Send request to Gemini
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    # Return generated guidance
    return response.text