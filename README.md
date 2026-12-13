🎓 CareerAI – AI-Powered Career Intelligence Platform

1. Project Overview

CareerAI is an AI-powered career intelligence platform designed to help students explore suitable career paths based on their education, interests, and current skills.

The platform combines a Python-based career recommendation engine with Google's Gemini AI to provide personalized career guidance and learning suggestions.

2. Key Features

- Student Profile Management
- Skill-Based Career Recommendations
- Career Matching Score Analysis
- Career Comparison Dashboard
- Gemini AI-Powered Career Guidance
- Personalized Learning Roadmap
- Interactive Web Application

3. Technologies Used

Technology| Purpose
Python| Backend programming
Streamlit| Web application interface
Pandas| Dataset processing
Google Gemini API| AI-powered career guidance
python-dotenv| Environment variable management
Git and GitHub| Version control

4. Project Structure

CareerAI-2026/
│
├── app.py
├── career_engine.py
├── ai_engine.py
├── test_ai.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── data/
│   └── careers.csv
│
└── screenshots/
    ├── 01_student_profile.png
    ├── 02_career_dashboard.png
    └── 03_ai_career_report.png

5. How It Works

1. Students enter their education level.
2. Students select their interests and current skills.
3. The career recommendation engine compares their skills with the demonstration career dataset.
4. The platform calculates skill-overlap matching scores.
5. Gemini AI generates personalized career guidance.
6. Students can explore career comparisons and learning roadmaps.

6. AI Integration

CareerAI uses Google's Gemini API to generate personalized educational and career guidance.

The AI provides:

- Student profile analysis
- Career explanations
- Skills improvement suggestions
- Learning recommendations
- Beginner-friendly project ideas

7. Dataset

The project uses a demonstration dataset stored in "data/careers.csv".

It contains career names, fields, descriptions, skills, and suggested study paths.

The dataset is intended for demonstration and does not represent verified employment requirements or live labour-market data.

8. Installation and Setup

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Move into the project directory:

cd CareerAI-2026

Create a virtual environment:

python -m venv .venv

Activate it on Windows PowerShell:

.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

9. Environment Configuration

Create a ".env" file in the project root directory.

Add your Gemini API configuration:

GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-2.5-flash

Never upload your actual API key to GitHub.

10. Run the Application

Start the Streamlit application:

streamlit run app.py

Open the local URL displayed in your terminal.

11. Important Notes

- Career matching scores represent skill overlap, not employment probabilities.
- Career recommendations are exploratory suggestions, not guaranteed outcomes.
- Students should verify educational and professional requirements independently.
- The dataset is a small demonstration dataset.

12. Project Screenshots

Application screenshots are available in the "screenshots/" folder.

13. Future Improvements

- Expand and validate the career dataset.
- Add user accounts and saved profiles.
- Introduce trained machine learning recommendation models.
- Add more career categories.
- Improve personalized learning recommendations.

14. Developer

CareerAI – AIML Buildathon 2026 Project

Built using Python, Streamlit, Pandas, and Google Gemini AI.