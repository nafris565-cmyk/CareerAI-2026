import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")


def get_client():
    """Create Gemini API client."""

    if not API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    return genai.Client(api_key=API_KEY)


def ask_gemini(prompt):
    """Send a prompt to Gemini and return its response."""

    if not MODEL_NAME:
        raise ValueError(
            "GEMINI_MODEL is missing. Check your .env file."
        )

    try:
        client = get_client()

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            return "AI returned an empty response."

        return response.text.strip()

    except Exception as error:
        return f"Gemini API Error: {str(error)}"


def generate_career_guidance(
    student_name,
    skills,
    interests,
    recommended_careers
):
    """Generate personalized educational career guidance."""

    prompt = f"""
You are a professional educational career guidance assistant.

Student name: {student_name}

Student skills:
{", ".join(skills)}

Student interests:
{", ".join(interests)}

Recommended careers:
{recommended_careers}

Create a structured career guidance report with:

1. Student Profile Summary
2. Strengths and Skills
3. Recommended Career Paths
4. Education Requirements
5. Skills to Develop
6. Learning Roadmap
7. Suggested Projects
8. Future Opportunities
9. Final Guidance

Instructions:
- Use clear and professional English.
- Give realistic educational advice.
- Do not guarantee employment or success.
- Explain that career matching is only a guide.
- Encourage students to explore different options.
"""

    return ask_gemini(prompt)


def generate_skill_guidance(
    career_name,
    existing_skills,
    missing_skills
):
    """Generate guidance for improving missing skills."""

    prompt = f"""
You are an educational AI skill development assistant.

Target career: {career_name}

Existing skills:
{", ".join(existing_skills)}

Skills to develop:
{", ".join(missing_skills)}

Create a practical learning plan containing:

1. Current Skill Overview
2. Important Skills to Develop
3. Beginner Learning Steps
4. Practice Activities
5. Project Suggestions
6. Progress Evaluation

Keep the advice realistic and beginner-friendly.
"""

    return ask_gemini(prompt)


def generate_chat_response(question, conversation_history=None):
    """Generate an AI career assistant response."""

    history = conversation_history or []

    prompt = f"""
You are CareerAI Assistant.

Your role is to help students understand:
- Careers
- Education
- Technology
- Software Engineering
- AI and Machine Learning
- DevOps and MLOps
- Professional skills
- Learning pathways

Conversation history:
{history}

Student question:
{question}

Answer clearly, accurately and professionally.
If information is uncertain, say so.
Do not promise guaranteed jobs or salaries.
"""

    return ask_gemini(prompt)