import streamlit as st
import pandas as pd

from career_engine import get_career_recommendations
from ai_engine import generate_ai_guidance


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="CareerAI | Career Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background-color: #151b2b;
}

.hero {
    padding: 30px;
    border-radius: 15px;
    background: linear-gradient(120deg, #172554, #312e81);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.metric-card {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}

.section-title {
    font-size: 25px;
    font-weight: bold;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: #94a3b8;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# SESSION STATE
# =====================================

if "recommendations" not in st.session_state:
    st.session_state["recommendations"] = None

if "guidance" not in st.session_state:
    st.session_state["guidance"] = None


# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("🎓 CareerAI")

st.sidebar.caption(
    "AI-Powered Career Intelligence"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Career Analyzer",
        "Career Dashboard",
        "AI Career Guidance",
        "Learning Roadmap"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Discover your career possibilities "
    "with AI-powered guidance."
)


# =====================================
# HOME PAGE
# =====================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to CareerAI 🎓</h1>
        <p>
        Discover career opportunities, analyze your skills,
        and explore personalized learning pathways
        using Artificial Intelligence.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.header("Your Career Journey Starts Here")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="metric-card">'
            '<h3>🎯 Career Analysis</h3>'
            '<p>Discover careers matching your skills.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="metric-card">'
            '<h3>🤖 AI Guidance</h3>'
            '<p>Get personalized career recommendations.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="metric-card">'
            '<h3>📚 Learning Roadmap</h3>'
            '<p>Explore skills and learning pathways.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("Project Overview")

    st.write(
        "CareerAI is an AI-powered educational career "
        "intelligence platform designed to help students "
        "explore suitable career paths based on their "
        "education, interests, and skills."
    )

    if st.session_state["recommendations"] is not None:
        st.success(
            "Your career analysis is available. "
            "Open Career Dashboard to view your results."
        )

    else:
        st.info(
            "Start by opening Career Analyzer "
            "from the sidebar."
        )


# =====================================
# CAREER ANALYZER
# =====================================

elif page == "Career Analyzer":

    st.title("🎯 Career Analyzer")

    st.write(
        "Enter your educational profile, interests, "
        "and current skills."
    )

    st.divider()

    education = st.selectbox(
        "Education Level",
        [
            "Ordinary Level",
            "Advanced Level",
            "Diploma",
            "Undergraduate",
            "Graduate"
        ]
    )

    interests = st.multiselect(
        "Your Interests",
        [
            "Technology",
            "Mathematics",
            "Science",
            "Business",
            "Healthcare",
            "Education",
            "Creative Design",
            "Engineering"
        ]
    )

    all_skills = [
        "Python",
        "Programming",
        "Mathematics",
        "Machine Learning",
        "Data Analysis",
        "Linux",
        "Cloud",
        "Git",
        "Networking",
        "Security",
        "Communication",
        "Problem Solving",
        "Creativity",
        "Design",
        "Statistics",
        "Biology",
        "Science",
        "Leadership"
    ]

    skills = st.multiselect(
        "Your Current Skills",
        all_skills
    )

    if st.button(
        "Analyze My Career",
        type="primary",
        use_container_width=True
    ):

        if not skills:
            st.warning(
                "Please select at least one skill."
            )

        else:

            with st.spinner(
                "Analyzing your career profile..."
            ):

                recommendations = get_career_recommendations(
                    skills
                )

                st.session_state["recommendations"] = recommendations
                st.session_state["education"] = education
                st.session_state["interests"] = interests
                st.session_state["skills"] = skills
                st.session_state["guidance"] = None

            st.success(
                "Career analysis completed successfully!"
            )

            st.info(
                "Open Career Dashboard to view your recommendations."
            )


# =====================================
# CAREER DASHBOARD
# =====================================

elif page == "Career Dashboard":

    st.title("📊 Career Dashboard")

    recommendations = st.session_state["recommendations"]

    if recommendations is None:

        st.info(
            "Please complete Career Analyzer first."
        )

    else:

        best_career = recommendations[0]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Careers Analyzed",
                len(recommendations)
            )

        with col2:
            st.metric(
                "Top Career",
                best_career["career"]
            )

        with col3:
            st.metric(
                "Highest Match",
                f'{best_career["score"]}%'
            )

        st.divider()

        st.subheader("Top Career Recommendations")

        for index, career in enumerate(
            recommendations,
            start=1
        ):

            with st.expander(
                f'{index}. {career["career"]} '
                f'- {career["score"]}% Match'
            ):

                st.write(career["description"])

                st.write(
                    "Field:",
                    career["field"]
                )

                st.write(
                    "Study Path:",
                    career["study_path"]
                )

                st.write(
                    "Matched Skills:",
                    career["matched_skills"]
                )

                st.write(
                    "Missing Skills:",
                    career["missing_skills"]
                )

        st.divider()

        st.subheader("Career Comparison Table")

        comparison_data = []

        for career in recommendations:

            comparison_data.append({
                "Career": career["career"],
                "Field": career["field"],
                "Match Score": career["score"],
                "Study Path": career["study_path"],
                "Matched Skills": ", ".join(
                    career["matched_skills"]
                ),
                "Missing Skills": ", ".join(
                    career["missing_skills"]
                )
            })

        comparison_df = pd.DataFrame(comparison_data)

        st.dataframe(
            comparison_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Career Matching Score Analysis")

        chart_data = comparison_df.set_index(
            "Career"
        )[["Match Score"]]

        st.bar_chart(chart_data)

        st.caption(
            "Matching scores represent skill overlap only. "
            "They are not predictions of career success."
        )


# =====================================
# AI CAREER GUIDANCE
# =====================================

elif page == "AI Career Guidance":

    st.title("🤖 AI Career Guidance")

    st.write(
        "Get personalized educational and career guidance "
        "powered by Gemini AI."
    )

    recommendations = st.session_state["recommendations"]

    if recommendations is None:

        st.info(
            "Please complete Career Analyzer first."
        )

    else:

        if st.button(
            "Generate AI Career Guidance",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Gemini AI is preparing your report..."
                ):

                    guidance = generate_ai_guidance(

                        education=st.session_state["education"],

                        interests=st.session_state["interests"],

                        skills=st.session_state["skills"],

                        recommendations=recommendations

                    )

                    st.session_state["guidance"] = guidance

            except Exception as error:

                st.error(
                    "Unable to generate AI guidance."
                )

                st.caption(str(error))

        if st.session_state["guidance"]:

            st.divider()

            st.subheader(
                "Your Personalized AI Career Report"
            )

            st.markdown(
                st.session_state["guidance"]
            )


# =====================================
# LEARNING ROADMAP
# =====================================

elif page == "Learning Roadmap":

    st.title("📚 Learning Roadmap")

    st.write(
        "Explore a beginner-friendly learning pathway "
        "for developing your technical skills."
    )

    roadmap = [
        {
            "phase": "Phase 1: Programming Fundamentals",
            "duration": "Weeks 1–4",
            "topics": [
                "Python fundamentals",
                "Variables and data types",
                "Functions and loops",
                "Problem solving"
            ]
        },
        {
            "phase": "Phase 2: Data and Mathematics",
            "duration": "Weeks 5–8",
            "topics": [
                "Statistics fundamentals",
                "Probability",
                "NumPy and Pandas",
                "Data analysis"
            ]
        },
        {
            "phase": "Phase 3: Machine Learning",
            "duration": "Weeks 9–12",
            "topics": [
                "Introduction to Machine Learning",
                "Supervised learning",
                "Classification and regression",
                "Model evaluation"
            ]
        },
        {
            "phase": "Phase 4: Practical Projects",
            "duration": "Ongoing",
            "topics": [
                "Build Python projects",
                "Practice Git and GitHub",
                "Create a project portfolio",
                "Explore AI applications"
            ]
        }
    ]

    for item in roadmap:

        with st.expander(
            f'{item["phase"]} ({item["duration"]})',
            expanded=True
        ):

            for topic in item["topics"]:
                st.write(f"• {topic}")

    st.divider()

    st.info(
        "This is a general beginner roadmap. "
        "Students should adapt it to their interests "
        "and educational requirements."
    )


# =====================================
# FOOTER
# =====================================

st.sidebar.divider()

st.sidebar.caption(
    "CareerAI | Version 1.0"
)

st.markdown("""
<div class="footer">
CareerAI | AI-Powered Career Intelligence Platform
<br>
Built with Python, Streamlit and Gemini AI
<br>
2026
</div>
""", unsafe_allow_html=True)