import streamlit as st
import pandas as pd

from career_engine import (
    calculate_career_match,
    get_all_careers,
    get_career_details
)
from ai_engine import (
    generate_career_guidance,
    generate_skill_guidance
)
from comparison_engine import compare_careers, get_best_match
from skill_gap_engine import calculate_skill_gap, get_skill_recommendations
from course_engine import recommend_courses
from chatbot_engine import get_chatbot_response
from progress_engine import (
    initialize_database,
    add_milestone,
    update_milestone,
    get_student_progress,
    get_progress_summary,
    log_activity,
    get_activity_history
)
from admin_engine import (
    verify_admin_password,
    get_admin_statistics,
    get_student_records
)
from pdf_engine import generate_career_pdf


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="CareerAI 3.0",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 2. PROFESSIONAL UI DESIGN
# ==========================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background-color: #0b1220;
    color: #f1f5f9;
}

[data-testid="stHeader"] {
    background-color: #0b1220;
}

[data-testid="stMain"] {
    background-color: #0b1220;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main headings */

h1, h2, h3, h4 {
    color: #f8fafc !important;
    font-weight: 750 !important;
    font-style: italic;
}

p, li, label {
    color: #dbeafe;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #10243a 0%,
        #0b1b30 100%
    );
}

[data-testid="stSidebar"] * {
    color: #f8fafc;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #cbd5e1;
}

/* Hero section */

.hero {
    padding: 38px;
    border-radius: 20px;
    background: linear-gradient(
        120deg,
        #10243a,
        #174b83,
        #2563a6
    );
    border: 1px solid #3979b8;
    margin-bottom: 30px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
}

.hero h1 {
    color: white !important;
    font-size: 36px;
    font-style: italic;
}

.hero h3 {
    color: #dbeafe !important;
    font-size: 21px;
}

.hero p {
    color: #e2e8f0;
    font-size: 15px;
    line-height: 1.8;
    font-style: italic;
}

/* Feature cards */

.feature-card {
    background: linear-gradient(
        145deg,
        #172b45,
        #102238
    );
    border: 1px solid #315578;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 16px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.20);
    transition: 0.2s ease;
}

.feature-card:hover {
    border-color: #60a5fa;
    transform: translateY(-3px);
}

.feature-card h4 {
    color: #93c5fd !important;
    font-size: 17px;
    font-style: italic;
    margin-bottom: 12px;
}

.feature-card p {
    color: #e2e8f0 !important;
    font-size: 14px;
    line-height: 1.6;
}

/* Information cards */

.metric-card {
    background-color: #14263d;
    border: 1px solid #315578;
    border-radius: 14px;
    padding: 20px;
}

/* Section titles */

.section-title {
    color: #93c5fd;
    font-size: 22px;
    font-weight: bold;
    font-style: italic;
    margin-top: 20px;
    margin-bottom: 15px;
}

/* Notes */

.small-note {
    color: #94a3b8 !important;
    font-size: 13px;
    font-style: italic;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(
        100deg,
        #2563eb,
        #1d4ed8
    );
    color: white !important;
    border: 1px solid #60a5fa;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #1e40af;
    border-color: #93c5fd;
}

/* Input fields */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {
    background-color: #172b45 !important;
    color: white !important;
    border-color: #456789 !important;
}

/* Dataframes */

[data-testid="stDataFrame"] {
    border: 1px solid #315578;
    border-radius: 10px;
}

/* Expander */

[data-testid="stExpander"] {
    background-color: #14263d;
    border: 1px solid #315578;
    border-radius: 10px;
}

/* Progress bar */

.stProgress > div > div {
    background-color: #2563eb;
}

/* Footer */

.footer {
    text-align: center;
    padding: 20px;
    color: #94a3b8;
}

.footer h4 {
    color: #93c5fd !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. SESSION STATE
# ==========================================================

DEFAULT_STATE = {
    "chat_history": [],
    "career_results": [],
    "student_name": "",
    "student_skills": [],
    "student_interests": [],
    "ai_report": "",
    "skill_gap_result": None,
    "skill_gap_career": "",
    "skill_gap_selected": [],
    "skill_guidance": "",
    "admin_authenticated": False,

    # Analyzer widget values
    "analyzer_student_name": "",
    "analyzer_skills": [],
    "analyzer_interests": []
}

for key, default_value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = default_value


# ==========================================================
# 4. DATABASE INITIALIZATION
# ==========================================================

try:
    initialize_database()
except Exception as error:
    st.error(f"Database initialization failed: {error}")


# ==========================================================
# 5. HELPER FUNCTIONS
# ==========================================================

def show_error(error):
    st.error(str(error))


def get_skill_options():

    careers = get_all_careers()
    skills = set()

    for value in careers["skills"]:

        for skill in str(value).split("|"):

            skill = skill.strip()

            if skill:
                skills.add(skill)

    return sorted(skills)


def get_interest_options():

    careers = get_all_careers()
    interests = set()

    for value in careers["interests"]:

        for interest in str(value).split("|"):

            interest = interest.strip()

            if interest:
                interests.add(interest)

    return sorted(interests)


def get_selected_career_results():
    return st.session_state.career_results


def get_career_list():

    careers = get_all_careers()

    return careers["career"].tolist()


def section_heading(title):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )


# ==========================================================
# 6. SIDEBAR NAVIGATION
# ==========================================================

with st.sidebar:

    st.title("🎓 CareerAI")

    st.caption("AI-Powered Career Intelligence")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Home",
            "Career Analyzer",
            "Career Dashboard",
            "Career Explorer",
            "Career Comparison",
            "Skill Gap Analyzer",
            "AI Career Guidance",
            "Learning Roadmap",
            "Course Recommendations",
            "AI Career Chatbot",
            "Student Progress Tracker",
            "Admin Dashboard"
        ]
    )

    st.divider()

    st.caption("CareerAI 3.0")
    st.caption("Educational Career Guidance Platform")


# ==========================================================
# 7. HOME PAGE
# ==========================================================

if page == "Home":

    st.title("Welcome to CareerAI 3.0")

    section_heading("🚀 Platform Features")

    features = [
        (
            "🎯 Career Analyzer",
            "Explore potential career matches using your skills and interests."
        ),
        (
            "📊 Career Dashboard",
            "Understand your career matching results and analysis."
        ),
        (
            "⚖️ Career Comparison",
            "Compare multiple career opportunities."
        ),
        (
            "🧠 Skill Gap Analyzer",
            "Identify the skills you may need to develop."
        ),
        (
            "🤖 AI Career Guidance",
            "Generate personalized educational career guidance."
        ),
        (
            "🗺️ Learning Roadmap",
            "Explore a structured learning journey for your target career."
        ),
        (
            "📚 Course Recommendations",
            "Discover learning resources for your chosen career."
        ),
        (
            "💬 AI Career Chatbot",
            "Ask questions about careers, education and technology."
        ),
        (
            "📈 Progress Tracker",
            "Record and monitor your learning milestones."
        )
    ]

    columns = st.columns(3)

    for index, (title, description) in enumerate(features):

        with columns[index % 3]:

            st.markdown(
                f"""
                <div class="feature-card">
                    <h4>{title}</h4>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.info(
        "CareerAI provides educational guidance. "
        "Career matching scores are estimates, not guarantees."
    )


# ==========================================================
# 8. CAREER ANALYZER
# ==========================================================

elif page == "Career Analyzer":

    st.title("🎯 AI Career Analyzer")

    st.write(
        "Enter your personal information, skills and interests "
        "to explore potential career matches."
    )

    try:

        skill_options = get_skill_options()
        interest_options = get_interest_options()

        # Keep saved student values available when returning
        # to the Career Analyzer.

        if (
            not st.session_state.analyzer_skills
            and st.session_state.student_skills
        ):
            st.session_state.analyzer_skills = [
                skill for skill in st.session_state.student_skills
                if skill in skill_options
            ]

        if (
            not st.session_state.analyzer_interests
            and st.session_state.student_interests
        ):
            st.session_state.analyzer_interests = [
                interest for interest in st.session_state.student_interests
                if interest in interest_options
            ]

        student_name = st.text_input(
            "Student Name",
            key="analyzer_student_name"
        )

        section_heading("🧩 Select Your Skills")

        selected_skills = st.multiselect(
            "Choose the skills you currently have",
            options=skill_options,
            key="analyzer_skills",
            placeholder="Select your skills..."
        )

        section_heading("❤️ Select Your Interests")

        selected_interests = st.multiselect(
            "Choose the subjects and activities you enjoy",
            options=interest_options,
            key="analyzer_interests",
            placeholder="Select your interests..."
        )

        st.caption(
            "You can select multiple skills and interests."
        )

        if st.button(
            "🚀 Analyze My Career",
            type="primary"
        ):

            if not student_name.strip():

                st.warning("Please enter your name.")

            elif not selected_skills and not selected_interests:

                st.warning(
                    "Please select at least one skill or interest."
                )

            else:

                try:

                    results = calculate_career_match(
                        selected_skills,
                        selected_interests
                    )

                    # Save student information
                    st.session_state.student_name = student_name.strip()

                    st.session_state.student_skills = list(
                        selected_skills
                    )

                    st.session_state.student_interests = list(
                        selected_interests
                    )

                    st.session_state.career_results = results

                    st.session_state.ai_report = ""

                    log_activity(
                        student_name.strip(),
                        "Completed Career Analysis"
                    )

                    st.success(
                        "Career analysis completed successfully!"
                    )

                except Exception as error:
                    show_error(error)

        results = get_selected_career_results()

        if results:

            section_heading("🏆 Your Career Recommendations")

            result_df = pd.DataFrame(results)

            display_df = result_df[
                [
                    "career",
                    "field",
                    "match_score",
                    "skill_score",
                    "interest_score"
                ]
            ].copy()

            display_df.columns = [
                "Career",
                "Field",
                "Overall Match (%)",
                "Skill Match (%)",
                "Interest Match (%)"
            ]

            st.dataframe(
                display_df,
                use_container_width=True,
                hide_index=True
            )

            best = results[0]

            st.success(
                f"Top career match: {best['career']} "
                f"({best['match_score']}%)"
            )

    except Exception as error:
        show_error(error)


# ==========================================================
# 9. CAREER DASHBOARD
# ==========================================================

elif page == "Career Dashboard":

    st.title("📊 Career Dashboard")

    results = get_selected_career_results()

    if not results:

        st.info(
            "Complete Career Analyzer first to view your dashboard."
        )

    else:

        best = results[0]

        col1, col2, col3 = st.columns(3)

        col1.metric("Top Career", best["career"])

        col2.metric(
            "Match Score",
            f"{best['match_score']}%"
        )

        col3.metric("Available Careers", len(results))

        section_heading("📈 Career Match Overview")

        chart_df = pd.DataFrame(results)

        chart_df = chart_df[
            ["career", "match_score"]
        ].set_index("career")

        st.bar_chart(chart_df)

        section_heading("🧩 Skill and Interest Analysis")

        analysis_df = pd.DataFrame(results)[
            [
                "career",
                "skill_score",
                "interest_score"
            ]
        ]

        analysis_df = analysis_df.set_index("career")

        st.bar_chart(analysis_df)


# ==========================================================
# 10. CAREER EXPLORER
# ==========================================================

elif page == "Career Explorer":

    st.title("🔍 Career Explorer")

    try:

        careers = get_all_careers()

        search = st.text_input("Search for a career")

        filtered = careers[
            careers["career"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

        if filtered.empty:
            st.warning("No matching careers found.")

        for _, career in filtered.iterrows():

            with st.expander(
                f"💼 {career['career']} — {career['field']}"
            ):

                st.write("**Description**")
                st.write(career["description"])

                st.write("**Education**")
                st.write(career["education"])

                st.write("**Study Path**")
                st.write(career["study_path"])

                st.write("**Required Skills**")
                st.write(career["skills"])

                st.write("**Interests**")
                st.write(career["interests"])

    except Exception as error:
        show_error(error)


# ==========================================================
# 11. CAREER COMPARISON
# ==========================================================

elif page == "Career Comparison":

    st.title("⚖️ Career Comparison System")

    results = get_selected_career_results()

    if not results:

        st.info("Complete Career Analyzer first.")

    else:

        career_names = [
            item["career"] for item in results
        ]

        selected = st.multiselect(
            "Choose careers to compare",
            career_names
        )

        if selected:

            comparison = compare_careers(
                results,
                selected
            )

            comparison_df = pd.DataFrame(comparison)

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

            best = get_best_match(comparison)

            if best:

                st.success(
                    f"Highest match among selected careers: "
                    f"{best['Career']} "
                    f"({best['Match Score']}%)"
                )


# ==========================================================
# 12. SKILL GAP ANALYZER
# ==========================================================

elif page == "Skill Gap Analyzer":

    st.title("🧠 AI Skill Gap Analyzer")

    try:

        career_names = get_career_list()

        target_career = st.selectbox(
            "Select Your Target Career",
            career_names
        )

        career_data = get_career_details(target_career)

        required_skills = [
            skill.strip()
            for skill in str(career_data["skills"]).split("|")
            if skill.strip()
        ]

        selected_skills = st.multiselect(
            "Select Your Existing Skills",
            get_skill_options(),
            key="gap_selected_skills"
        )

        if st.button("Analyze Skill Gap"):

            gap = calculate_skill_gap(
                selected_skills,
                required_skills
            )

            st.session_state.skill_gap_result = gap
            st.session_state.skill_gap_career = target_career
            st.session_state.skill_gap_selected = list(selected_skills)
            st.session_state.skill_guidance = ""

        gap = st.session_state.skill_gap_result

        if (
            gap
            and st.session_state.skill_gap_career == target_career
        ):

            section_heading("📊 Your Skill Gap Results")

            st.metric(
                "Skill Completion",
                f"{gap['completion_percentage']}%"
            )

            st.progress(
                gap["completion_percentage"] / 100
            )

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("Matched Skills")

                for skill in gap["matched_skills"]:
                    st.write(f"✅ {skill}")

            with col2:

                st.subheader("Skills to Develop")

                for skill in gap["missing_skills"]:
                    st.write(f"📌 {skill}")

            recommendations = get_skill_recommendations(
                gap["missing_skills"]
            )

            if recommendations:

                section_heading("📚 Learning Recommendations")

                st.dataframe(
                    pd.DataFrame(recommendations),
                    use_container_width=True,
                    hide_index=True
                )

            if st.button("Generate AI Skill Guidance"):

                with st.spinner("Generating AI guidance..."):

                    guidance = generate_skill_guidance(
                        target_career,
                        st.session_state.skill_gap_selected,
                        gap["missing_skills"]
                    )

                    st.session_state.skill_guidance = guidance

            if st.session_state.skill_guidance:

                section_heading("🤖 AI Skill Development Plan")

                st.markdown(
                    st.session_state.skill_guidance
                )

    except Exception as error:
        show_error(error)


# ==========================================================
# 13. AI CAREER GUIDANCE
# ==========================================================

elif page == "AI Career Guidance":

    st.title("🤖 AI Career Guidance Generator")

    results = get_selected_career_results()

    if not results:

        st.info(
            "Complete Career Analyzer before generating AI guidance."
        )

    else:

        st.write(
            f"**Student:** {st.session_state.student_name}"
        )

        section_heading("🧩 Your Selected Skills")

        st.write(
            ", ".join(st.session_state.student_skills)
            or "Not provided"
        )

        section_heading("❤️ Your Selected Interests")

        st.write(
            ", ".join(st.session_state.student_interests)
            or "Not provided"
        )

        if st.button(
            "Generate My AI Career Report",
            type="primary"
        ):

            with st.spinner(
                "Generating your personalized report..."
            ):

                recommendations = "\n".join(
                    [
                        f"{item['career']}: {item['match_score']}%"
                        for item in results[:5]
                    ]
                )

                report = generate_career_guidance(
                    st.session_state.student_name or "Student",
                    st.session_state.student_skills,
                    st.session_state.student_interests,
                    recommendations
                )

                st.session_state.ai_report = report

                log_activity(
                    st.session_state.student_name or "Student",
                    "Generated AI Career Guidance"
                )

        if st.session_state.ai_report:

            section_heading("📄 Your Personalized AI Report")

            st.markdown(
                st.session_state.ai_report
            )

            try:

                pdf_bytes = generate_career_pdf(
                    st.session_state.student_name or "Student",
                    results,
                    st.session_state.ai_report
                )

                st.download_button(
                    label="📄 Download Career Report (PDF)",
                    data=pdf_bytes,
                    file_name="CareerAI_Career_Report.pdf",
                    mime="application/pdf"
                )

            except Exception as error:
                show_error(error)


# ==========================================================
# 14. LEARNING ROADMAP
# ==========================================================

elif page == "Learning Roadmap":

    st.title("🗺️ Personalized Learning Roadmap")

    try:

        career_names = get_career_list()

        target_career = st.selectbox(
            "Select Your Target Career",
            career_names
        )

        details = get_career_details(target_career)

        section_heading(f"🎯 Roadmap: {target_career}")

        roadmap_steps = [
            ("Stage 1 - Education", details["education"]),
            ("Stage 2 - Study Path", details["study_path"]),
            ("Stage 3 - Required Skills", details["skills"]),
            ("Stage 4 - Career Interests", details["interests"])
        ]

        for title, description in roadmap_steps:

            with st.expander(title, expanded=True):
                st.write(description)

        st.info(
            "Follow these stages progressively. "
            "Adapt the roadmap according to your learning needs."
        )

    except Exception as error:
        show_error(error)


# ==========================================================
# 15. COURSE RECOMMENDATIONS
# ==========================================================

elif page == "Course Recommendations":

    st.title("📚 Course Recommendation System")

    try:

        career_names = get_career_list()

        target_career = st.selectbox(
            "Select Your Career",
            career_names
        )

        details = get_career_details(target_career)

        career_skills = [
            skill.strip()
            for skill in str(details["skills"]).split("|")
            if skill.strip()
        ]

        st.write(
            "These courses are selected using the career field "
            "and its required skills."
        )

        courses = recommend_courses(
            details["field"],
            career_skills
        )

        if courses:

            course_df = pd.DataFrame(courses)

            st.dataframe(
                course_df[
                    [
                        "course_name",
                        "field",
                        "skill",
                        "platform",
                        "level",
                        "url"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            section_heading("🔗 Course Links")

            for course in courses:

                st.markdown(
                    f"- [{course['course_name']}]"
                    f"({course['url']}) — {course['platform']}"
                )

        else:

            st.warning(
                "No matching courses found in courses.csv."
            )

    except Exception as error:
        show_error(error)


# ==========================================================
# 16. AI CAREER CHATBOT
# ==========================================================

elif page == "AI Career Chatbot":

    st.title("💬 CareerAI Assistant")

    st.write(
        "Ask questions about careers, education, "
        "technology and learning."
    )

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_message = st.chat_input(
        "Ask your career question..."
    )

    if user_message:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.markdown(user_message)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = get_chatbot_response(
                    user_message,
                    st.session_state.chat_history[:-1]
                )

                st.markdown(response)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })

    if st.button("Clear Chat History"):

        st.session_state.chat_history = []

        st.rerun()


# ==========================================================
# 17. STUDENT PROGRESS TRACKER
# ==========================================================

elif page == "Student Progress Tracker":

    st.title("📈 Student Progress Tracker")

    student_name = st.text_input(
        "Enter Student Name",
        value=st.session_state.student_name,
        key="progress_student_name"
    )

    target_career = st.text_input(
        "Target Career",
        key="progress_target_career"
    )

    milestone = st.text_input(
        "Learning Milestone",
        key="progress_milestone"
    )

    if st.button("Add Learning Milestone"):

        if (
            student_name.strip()
            and target_career.strip()
            and milestone.strip()
        ):

            try:

                add_milestone(
                    student_name.strip(),
                    target_career.strip(),
                    milestone.strip()
                )

                log_activity(
                    student_name.strip(),
                    f"Added milestone: {milestone}"
                )

                st.success("Milestone saved!")

                st.rerun()

            except Exception as error:
                show_error(error)

        else:

            st.warning("Please complete all fields.")

    if student_name.strip():

        try:

            records = get_student_progress(
                student_name.strip()
            )

            summary = get_progress_summary(
                student_name.strip()
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Milestones",
                summary["total_milestones"]
            )

            col2.metric(
                "Completed",
                summary["completed_milestones"]
            )

            col3.metric(
                "Progress",
                f"{summary['completion_percentage']}%"
            )

            st.progress(
                summary["completion_percentage"] / 100
            )

            section_heading("📝 Your Learning Milestones")

            for record in records:

                completed = st.checkbox(
                    record["milestone"],
                    value=bool(record["completed"]),
                    key=f"milestone_{record['id']}"
                )

                if completed != bool(record["completed"]):

                    update_milestone(
                        student_name.strip(),
                        record["career"],
                        record["milestone"],
                        completed
                    )

                    st.rerun()

            section_heading("📚 Activity History")

            activity = get_activity_history(
                student_name.strip()
            )

            if activity:

                st.dataframe(
                    pd.DataFrame(activity),
                    use_container_width=True,
                    hide_index=True
                )

        except Exception as error:
            show_error(error)


# ==========================================================
# 18. ADMIN DASHBOARD
# ==========================================================

elif page == "Admin Dashboard":

    st.title("🔐 Admin Dashboard")

    if not st.session_state.admin_authenticated:

        password = st.text_input(
            "Admin Password",
            type="password"
        )

        if st.button("Login"):

            if verify_admin_password(password):

                st.session_state.admin_authenticated = True

                st.rerun()

            else:

                st.error("Incorrect admin password.")

    else:

        st.success("Admin authentication successful.")

        if st.button("Logout"):

            st.session_state.admin_authenticated = False

            st.rerun()

        try:

            stats = get_admin_statistics()

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Students",
                stats["total_students"]
            )

            col2.metric(
                "Total Milestones",
                stats["total_milestones"]
            )

            col3.metric(
                "Completed Milestones",
                stats["completed_milestones"]
            )

            col4, col5 = st.columns(2)

            col4.metric(
                "Pending Milestones",
                stats["pending_milestones"]
            )

            col5.metric(
                "Activities",
                stats["total_activities"]
            )

            section_heading("👨‍🎓 Student Records")

            records = get_student_records()

            if records:

                st.dataframe(
                    pd.DataFrame(records),
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "No student progress records available."
                )

        except Exception as error:
            show_error(error)


# ==========================================================
# 19. FOOTER
# ==========================================================

if page != "Home":

    st.divider()

    st.markdown("""
    <div class="footer">
        <h4>CareerAI 3.0</h4>
        <p>AI-Powered Career Intelligence Platform</p>
        <p class="small-note">
            Educational guidance only.
            Career matches are estimates, not guarantees.
        </p>
    </div>
    """, unsafe_allow_html=True)