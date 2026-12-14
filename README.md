🚀 CareerAI 3.0 – AI-Powered Career Intelligence Platform

CareerAI 3.0 is an AI-powered career guidance platform designed to help students explore career opportunities, identify skill gaps, compare career paths, and build personalized learning roadmaps.

The platform combines a Python-based career recommendation engine with Google Gemini AI to provide personalized career guidance.

1. Project Overview

CareerAI 3.0 helps students make informed educational and career decisions through data-driven recommendations and AI-powered assistance.

2. Key Features

1. Career Analyzer – Recommends suitable careers based on skills and interests.
2. Career Dashboard – Displays career-related information and insights.
3. Career Explorer – Explore different career opportunities.
4. Career Comparison – Compare multiple career paths.
5. Skill Gap Analyzer – Identifies skills that may need improvement.
6. AI Career Guidance – Generates personalized career guidance using Gemini AI.
7. Learning Roadmap – Provides structured learning suggestions.
8. Course Recommendations – Helps students explore relevant courses.
9. AI Career Chatbot – Answers career-related questions.
10. Student Progress Tracker – Tracks student learning progress.
11. Admin Dashboard – Provides administrative functionality.
12. PDF Career Reports – Generates downloadable career reports.

3. Technologies Used

- Python
- Streamlit
- Pandas
- Google Gemini API
- Google Gen AI SDK
- SQLite
- ReportLab
- Git and GitHub

4. AI and Recommendation System

CareerAI uses a hybrid approach:

- A rule-based recommendation engine compares student skills and interests with career dataset information.
- The career matching score uses a weighted calculation:
  - Skills: 70%
  - Interests: 30%
- Google Gemini AI generates personalized career guidance and conversational responses.

Note: The career matching engine uses rule-based scoring rather than a trained machine-learning prediction model.

5. Dataset

The project includes career information stored in:

- "data/careers.csv"
- "data/courses.csv"

The career dataset contains 62 career records with information such as career name, field, description, education, study path, skills, and interests.

6. Project Structure

CareerAI-2026/
│
├── app.py
├── career_engine.py
├── ai_engine.py
├── chatbot_engine.py
├── comparison_engine.py
├── skill_gap_engine.py
├── course_engine.py
├── progress_engine.py
├── admin_engine.py
├── pdf_engine.py
│
├── data/
│   ├── careers.csv
│   └── courses.csv
│
├── database/
│
├── screenshort/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md

7. Installation and Setup

Step 1 – Clone the Repository

git clone https://github.com/nafris565-cmyk/CareerAI-2026.git

Step 2 – Open the Project

cd CareerAI-2026

Step 3 – Create a Virtual Environment

python -m venv .venv

Step 4 – Activate the Environment

Windows PowerShell:

.venv\Scripts\Activate.ps1

Step 5 – Install Dependencies

pip install -r requirements.txt

8. Environment Configuration

Create a ".env" file in the project root directory.

Add the following configuration:

GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
ADMIN_PASSWORD=your_admin_password

Replace the placeholder values with your own configuration.

Security: Never upload your actual ".env" file or API key to GitHub.

9. Run the Application

Start the application using:

streamlit run app.py

The application will open in your browser through Streamlit.

10. Database

CareerAI uses SQLite for local student progress storage.

The database is managed by the application's progress functionality.

11. Screenshots

Application screenshots are available in the "screenshort/" folder.

They demonstrate the application's interface, career dashboard, AI-generated guidance, and student profile.

12. Future Improvements

- Advanced machine-learning career recommendations.
- More career and course datasets.
- Additional language support.
- Enhanced student analytics.
- Improved AI-powered learning recommendations.

13. Author

Project Name: CareerAI 3.0
Category: AI-Powered Education and Career Intelligence
Technologies: Python, Streamlit, Google Gemini AI

14. GitHub Repository

"CareerAI 3.0 – GitHub Repository" (https://github.com/nafris565-cmyk/CareerAI-2026)

---

CareerAI 3.0 – Discover Your Skills. Explore Your Future. Build Your Career.