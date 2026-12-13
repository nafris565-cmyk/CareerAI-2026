import streamlit as st
import pandas as pd

from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from career_engine import (
    get_career_recommendations,
    load_careers
)

from ai_engine import generate_ai_guidance


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="CareerAI | Career Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================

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

.footer {
    text-align: center;
    color: #94a3b8;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "recommendations": None,
    "guidance": None,
    "education": "",
    "interests": [],
    "skills": [],
    "selected_roadmap": None
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# CAREER ROADMAP DATABASE
# =====================================================

ROADMAPS = {

    "Technology": [
        {
            "phase": "Phase 1: Technical Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Computer fundamentals",
                "Programming fundamentals",
                "Problem solving",
                "Git and GitHub basics"
            ]
        },
        {
            "phase": "Phase 2: Core Technical Skills",
            "duration": "Weeks 5–8",
            "topics": [
                "Learn the main technologies for your career",
                "Build small practical applications",
                "Understand databases",
                "Practice debugging"
            ]
        },
        {
            "phase": "Phase 3: Professional Development",
            "duration": "Weeks 9–12",
            "topics": [
                "Advanced technical concepts",
                "Software development practices",
                "Security fundamentals",
                "Team collaboration"
            ]
        },
        {
            "phase": "Phase 4: Projects and Portfolio",
            "duration": "Ongoing",
            "topics": [
                "Build real-world projects",
                "Publish projects on GitHub",
                "Create a professional portfolio",
                "Prepare for internships and interviews"
            ]
        }
    ],

    "Healthcare": [
        {
            "phase": "Phase 1: Science Foundations",
            "duration": "School Level",
            "topics": [
                "Biology",
                "Chemistry",
                "Physics fundamentals",
                "Scientific learning"
            ]
        },
        {
            "phase": "Phase 2: Academic Preparation",
            "duration": "Pre-University",
            "topics": [
                "Study relevant science subjects",
                "Develop communication skills",
                "Understand human biology",
                "Prepare for required entrance qualifications"
            ]
        },
        {
            "phase": "Phase 3: Professional Education",
            "duration": "University / Professional Training",
            "topics": [
                "Complete an accredited healthcare qualification",
                "Study relevant medical subjects",
                "Complete supervised practical training",
                "Follow professional ethical standards"
            ]
        },
        {
            "phase": "Phase 4: Career Development",
            "duration": "After Qualification",
            "topics": [
                "Meet professional registration requirements",
                "Gain supervised professional experience",
                "Continue professional development",
                "Explore specialist training where applicable"
            ]
        }
    ],

    "Law": [
        {
            "phase": "Phase 1: Academic Foundations",
            "duration": "School Level",
            "topics": [
                "Language and communication",
                "History and social studies",
                "Critical thinking",
                "Reading and writing"
            ]
        },
        {
            "phase": "Phase 2: Legal Education Preparation",
            "duration": "Pre-University",
            "topics": [
                "Develop analytical thinking",
                "Improve public speaking",
                "Practice research and writing",
                "Understand society and government"
            ]
        },
        {
            "phase": "Phase 3: Legal Education",
            "duration": "University / Professional Training",
            "topics": [
                "Study an accredited legal qualification",
                "Learn legal research methods",
                "Understand legal systems",
                "Complete required professional training"
            ]
        },
        {
            "phase": "Phase 4: Professional Development",
            "duration": "After Qualification",
            "topics": [
                "Meet jurisdiction-specific admission requirements",
                "Develop legal research skills",
                "Gain supervised experience",
                "Maintain professional ethics"
            ]
        }
    ],

    "Business": [
        {
            "phase": "Phase 1: Business Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Introduction to business",
                "Basic accounting",
                "Communication skills",
                "Business mathematics"
            ]
        },
        {
            "phase": "Phase 2: Business Skills",
            "duration": "Weeks 5–8",
            "topics": [
                "Marketing fundamentals",
                "Financial literacy",
                "Leadership",
                "Customer understanding"
            ]
        },
        {
            "phase": "Phase 3: Practical Business Learning",
            "duration": "Weeks 9–12",
            "topics": [
                "Business planning",
                "Market research",
                "Business analysis",
                "Digital business tools"
            ]
        },
        {
            "phase": "Phase 4: Professional Development",
            "duration": "Ongoing",
            "topics": [
                "Complete practical business projects",
                "Develop a portfolio",
                "Improve decision-making",
                "Explore internships and business opportunities"
            ]
        }
    ],

    "Education": [
        {
            "phase": "Phase 1: Subject Foundations",
            "duration": "School Level",
            "topics": [
                "Develop strong subject knowledge",
                "Improve communication",
                "Practice writing and speaking",
                "Develop critical thinking"
            ]
        },
        {
            "phase": "Phase 2: Teaching Preparation",
            "duration": "Pre-University",
            "topics": [
                "Understand learning methods",
                "Practice explaining concepts",
                "Develop presentation skills",
                "Learn educational technology"
            ]
        },
        {
            "phase": "Phase 3: Professional Education",
            "duration": "University / Training",
            "topics": [
                "Complete a relevant teaching qualification",
                "Study educational psychology",
                "Learn lesson planning",
                "Complete supervised teaching practice"
            ]
        },
        {
            "phase": "Phase 4: Teaching Development",
            "duration": "Ongoing",
            "topics": [
                "Develop classroom management",
                "Create educational materials",
                "Use digital learning tools",
                "Continue professional development"
            ]
        }
    ],

    "Engineering": [
        {
            "phase": "Phase 1: Mathematics and Science",
            "duration": "School Level",
            "topics": [
                "Mathematics",
                "Physics",
                "Chemistry where relevant",
                "Problem solving"
            ]
        },
        {
            "phase": "Phase 2: Engineering Foundations",
            "duration": "Pre-University",
            "topics": [
                "Study relevant mathematics",
                "Understand engineering principles",
                "Develop technical drawing skills",
                "Practice analytical thinking"
            ]
        },
        {
            "phase": "Phase 3: Engineering Education",
            "duration": "University",
            "topics": [
                "Complete an accredited engineering degree",
                "Study specialist engineering subjects",
                "Complete laboratory work",
                "Participate in practical projects"
            ]
        },
        {
            "phase": "Phase 4: Professional Experience",
            "duration": "Ongoing",
            "topics": [
                "Complete required industry training",
                "Build engineering project experience",
                "Understand safety standards",
                "Explore professional registration"
            ]
        }
    ],

    "Creative": [
        {
            "phase": "Phase 1: Creative Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Understand design principles",
                "Develop creativity",
                "Study visual communication",
                "Practice observation"
            ]
        },
        {
            "phase": "Phase 2: Digital Skills",
            "duration": "Weeks 5–8",
            "topics": [
                "Learn relevant design software",
                "Understand colour and typography",
                "Practice creative techniques",
                "Study professional design examples"
            ]
        },
        {
            "phase": "Phase 3: Portfolio Development",
            "duration": "Weeks 9–12",
            "topics": [
                "Create original design projects",
                "Practice client-focused design",
                "Learn feedback and revision",
                "Build a portfolio"
            ]
        },
        {
            "phase": "Phase 4: Professional Growth",
            "duration": "Ongoing",
            "topics": [
                "Develop a professional portfolio",
                "Explore internships",
                "Learn industry tools",
                "Improve creative communication"
            ]
        }
    ],

    "Science": [
        {
            "phase": "Phase 1: Science Foundations",
            "duration": "School Level",
            "topics": [
                "Mathematics",
                "Biology",
                "Chemistry",
                "Physics"
            ]
        },
        {
            "phase": "Phase 2: Scientific Methods",
            "duration": "Weeks 5–8",
            "topics": [
                "Scientific observation",
                "Research methods",
                "Experimental thinking",
                "Data interpretation"
            ]
        },
        {
            "phase": "Phase 3: Advanced Study",
            "duration": "University",
            "topics": [
                "Study a relevant science degree",
                "Develop laboratory skills",
                "Learn statistics",
                "Practice scientific research"
            ]
        },
        {
            "phase": "Phase 4: Research Development",
            "duration": "Ongoing",
            "topics": [
                "Complete research projects",
                "Analyze scientific findings",
                "Develop academic writing",
                "Explore postgraduate opportunities"
            ]
        }
    ],

    "Agriculture": [
        {
            "phase": "Phase 1: Agricultural Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Plant biology",
                "Soil science",
                "Environmental science",
                "Agricultural basics"
            ]
        },
        {
            "phase": "Phase 2: Agricultural Technology",
            "duration": "Weeks 5–8",
            "topics": [
                "Modern farming methods",
                "Crop management",
                "Agricultural data",
                "Sustainable agriculture"
            ]
        },
        {
            "phase": "Phase 3: Professional Learning",
            "duration": "University / Training",
            "topics": [
                "Study agricultural science",
                "Learn agricultural technology",
                "Complete field research",
                "Understand environmental management"
            ]
        },
        {
            "phase": "Phase 4: Practical Development",
            "duration": "Ongoing",
            "topics": [
                "Participate in agricultural projects",
                "Explore smart farming",
                "Study sustainable production",
                "Build practical experience"
            ]
        }
    ],

    "Media": [
        {
            "phase": "Phase 1: Communication Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Writing and communication",
                "Media literacy",
                "Research methods",
                "Storytelling"
            ]
        },
        {
            "phase": "Phase 2: Media Skills",
            "duration": "Weeks 5–8",
            "topics": [
                "Digital media tools",
                "Content planning",
                "Video and audio basics",
                "Audience understanding"
            ]
        },
        {
            "phase": "Phase 3: Portfolio Development",
            "duration": "Weeks 9–12",
            "topics": [
                "Create original media projects",
                "Practice editing",
                "Develop research skills",
                "Build a media portfolio"
            ]
        },
        {
            "phase": "Phase 4: Professional Growth",
            "duration": "Ongoing",
            "topics": [
                "Explore media opportunities",
                "Develop professional communication",
                "Understand media ethics",
                "Continue learning"
            ]
        }
    ],

    "Architecture": [
        {
            "phase": "Phase 1: Design Foundations",
            "duration": "School Level",
            "topics": [
                "Mathematics",
                "Art and design",
                "Spatial thinking",
                "Creative problem solving"
            ]
        },
        {
            "phase": "Phase 2: Technical Preparation",
            "duration": "Weeks 5–8",
            "topics": [
                "Technical drawing",
                "Building concepts",
                "Design principles",
                "Computer-aided design basics"
            ]
        },
        {
            "phase": "Phase 3: Professional Education",
            "duration": "University / Professional Training",
            "topics": [
                "Complete a recognized architecture qualification",
                "Learn architectural design",
                "Study building technology",
                "Complete design projects"
            ]
        },
        {
            "phase": "Phase 4: Professional Development",
            "duration": "Ongoing",
            "topics": [
                "Build an architecture portfolio",
                "Gain supervised practical experience",
                "Understand building regulations",
                "Meet professional registration requirements"
            ]
        }
    ],

    "Aviation": [
        {
            "phase": "Phase 1: Academic Foundations",
            "duration": "School Level",
            "topics": [
                "Mathematics",
                "Physics",
                "English communication",
                "Problem solving"
            ]
        },
        {
            "phase": "Phase 2: Aviation Preparation",
            "duration": "Pre-Training",
            "topics": [
                "Understand aviation fundamentals",
                "Study navigation concepts",
                "Learn aviation terminology",
                "Research approved training routes"
            ]
        },
        {
            "phase": "Phase 3: Approved Professional Training",
            "duration": "As required by the authority",
            "topics": [
                "Meet aviation medical requirements",
                "Complete approved flight training",
                "Pass required examinations",
                "Obtain the appropriate licence"
            ]
        },
        {
            "phase": "Phase 4: Career Development",
            "duration": "Ongoing",
            "topics": [
                "Build flight experience",
                "Maintain licence requirements",
                "Complete recurrent training",
                "Follow aviation safety standards"
            ]
        }
    ],

    "Hospitality": [
        {
            "phase": "Phase 1: Service Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Communication skills",
                "Customer service",
                "Teamwork",
                "Professional behaviour"
            ]
        },
        {
            "phase": "Phase 2: Hospitality Skills",
            "duration": "Weeks 5–8",
            "topics": [
                "Hospitality operations",
                "Service management",
                "Business fundamentals",
                "Problem solving"
            ]
        },
        {
            "phase": "Phase 3: Professional Training",
            "duration": "Training / Education",
            "topics": [
                "Complete relevant hospitality education",
                "Gain practical experience",
                "Learn management systems",
                "Understand service standards"
            ]
        },
        {
            "phase": "Phase 4: Career Growth",
            "duration": "Ongoing",
            "topics": [
                "Develop leadership skills",
                "Gain industry experience",
                "Explore management opportunities",
                "Continue professional development"
            ]
        }
    ]
}


# =====================================================
# CAREER-SPECIFIC ROADMAP OVERRIDES
# =====================================================

SPECIAL_ROADMAPS = {

    "devops": [
        {
            "phase": "Phase 1: Linux and Networking",
            "duration": "Weeks 1–4",
            "topics": [
                "Linux command line",
                "File permissions and processes",
                "Networking fundamentals",
                "Bash scripting"
            ]
        },
        {
            "phase": "Phase 2: Development Tools",
            "duration": "Weeks 5–8",
            "topics": [
                "Git and GitHub",
                "Python fundamentals",
                "CI/CD concepts",
                "Docker fundamentals"
            ]
        },
        {
            "phase": "Phase 3: Cloud and Automation",
            "duration": "Weeks 9–12",
            "topics": [
                "Cloud computing fundamentals",
                "Infrastructure as Code concepts",
                "Container orchestration concepts",
                "Monitoring and logging"
            ]
        },
        {
            "phase": "Phase 4: DevOps Projects",
            "duration": "Ongoing",
            "topics": [
                "Build a CI/CD pipeline",
                "Deploy a sample application",
                "Create a Docker project",
                "Document projects on GitHub"
            ]
        }
    ],

    "mlops": [
        {
            "phase": "Phase 1: Python and Data",
            "duration": "Weeks 1–4",
            "topics": [
                "Python programming",
                "Statistics and mathematics",
                "Pandas and NumPy",
                "Git and GitHub"
            ]
        },
        {
            "phase": "Phase 2: Machine Learning",
            "duration": "Weeks 5–8",
            "topics": [
                "Machine learning fundamentals",
                "Model training and evaluation",
                "Data preparation",
                "Experiment tracking concepts"
            ]
        },
        {
            "phase": "Phase 3: MLOps Tools",
            "duration": "Weeks 9–12",
            "topics": [
                "Linux and Docker",
                "Model deployment",
                "CI/CD for machine learning",
                "Model monitoring concepts"
            ]
        },
        {
            "phase": "Phase 4: MLOps Projects",
            "duration": "Ongoing",
            "topics": [
                "Build a machine learning pipeline",
                "Deploy a trained model",
                "Track experiments",
                "Document your project"
            ]
        }
    ],

    "cybersecurity": [
        {
            "phase": "Phase 1: Security Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Computer fundamentals",
                "Networking basics",
                "Linux fundamentals",
                "Security principles"
            ]
        },
        {
            "phase": "Phase 2: Security Knowledge",
            "duration": "Weeks 5–8",
            "topics": [
                "Authentication and access control",
                "Cryptography fundamentals",
                "System security",
                "Security awareness"
            ]
        },
        {
            "phase": "Phase 3: Defensive Security",
            "duration": "Weeks 9–12",
            "topics": [
                "Log analysis",
                "Incident response concepts",
                "Security monitoring",
                "Risk management"
            ]
        },
        {
            "phase": "Phase 4: Safe Practical Learning",
            "duration": "Ongoing",
            "topics": [
                "Use legal cybersecurity learning labs",
                "Practice defensive security exercises",
                "Study security case studies",
                "Build a security learning portfolio"
            ]
        }
    ],

    "data scientist": [
        {
            "phase": "Phase 1: Data Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Python",
                "Statistics",
                "Probability",
                "Data analysis"
            ]
        },
        {
            "phase": "Phase 2: Data Tools",
            "duration": "Weeks 5–8",
            "topics": [
                "NumPy and Pandas",
                "SQL",
                "Data visualization",
                "Data cleaning"
            ]
        },
        {
            "phase": "Phase 3: Machine Learning",
            "duration": "Weeks 9–12",
            "topics": [
                "Supervised learning",
                "Unsupervised learning",
                "Model evaluation",
                "Feature engineering"
            ]
        },
        {
            "phase": "Phase 4: Data Projects",
            "duration": "Ongoing",
            "topics": [
                "Complete data analysis projects",
                "Build predictive models",
                "Present findings",
                "Create a portfolio"
            ]
        }
    ],

    "software engineer": [
        {
            "phase": "Phase 1: Programming Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Python or Java fundamentals",
                "Variables and functions",
                "Loops and conditions",
                "Problem solving"
            ]
        },
        {
            "phase": "Phase 2: Software Development",
            "duration": "Weeks 5–8",
            "topics": [
                "Object-oriented programming",
                "Data structures and algorithms",
                "Git and GitHub",
                "Database fundamentals"
            ]
        },
        {
            "phase": "Phase 3: Application Development",
            "duration": "Weeks 9–12",
            "topics": [
                "Web or application development",
                "Software testing",
                "API fundamentals",
                "Debugging"
            ]
        },
        {
            "phase": "Phase 4: Portfolio",
            "duration": "Ongoing",
            "topics": [
                "Build complete applications",
                "Write clean code",
                "Publish projects",
                "Prepare for technical interviews"
            ]
        }
    ],

    "doctor": [
        {
            "phase": "Phase 1: Science Preparation",
            "duration": "School Level",
            "topics": [
                "Biology",
                "Chemistry",
                "Physics",
                "English and communication"
            ]
        },
        {
            "phase": "Phase 2: Medical Education Entry",
            "duration": "Pre-University",
            "topics": [
                "Meet the relevant university entry requirements",
                "Develop scientific knowledge",
                "Build study skills",
                "Research recognized medical programmes"
            ]
        },
        {
            "phase": "Phase 3: Medical Training",
            "duration": "University and Clinical Training",
            "topics": [
                "Complete a recognized medical degree",
                "Study clinical subjects",
                "Complete supervised clinical training",
                "Meet local registration requirements"
            ]
        },
        {
            "phase": "Phase 4: Professional Development",
            "duration": "After Qualification",
            "topics": [
                "Complete required internship or supervised practice",
                "Maintain professional registration",
                "Continue medical education",
                "Explore specialist training"
            ]
        }
    ],

    "lawyer": [
        {
            "phase": "Phase 1: Academic Preparation",
            "duration": "School Level",
            "topics": [
                "Language skills",
                "History and social studies",
                "Critical thinking",
                "Public speaking"
            ]
        },
        {
            "phase": "Phase 2: Legal Studies Preparation",
            "duration": "Pre-University",
            "topics": [
                "Improve reading and writing",
                "Practice research",
                "Develop logical reasoning",
                "Understand government and society"
            ]
        },
        {
            "phase": "Phase 3: Legal Qualification",
            "duration": "University / Professional Training",
            "topics": [
                "Complete recognized legal education",
                "Study legal systems",
                "Complete required professional training",
                "Meet local admission requirements"
            ]
        },
        {
            "phase": "Phase 4: Professional Development",
            "duration": "Ongoing",
            "topics": [
                "Develop legal research skills",
                "Gain supervised experience",
                "Build professional communication",
                "Follow legal ethics"
            ]
        }
    ],

    "teacher": [
        {
            "phase": "Phase 1: Subject Knowledge",
            "duration": "School Level",
            "topics": [
                "Build strong knowledge in your chosen subject",
                "Improve communication",
                "Practice explaining concepts",
                "Develop presentation skills"
            ]
        },
        {
            "phase": "Phase 2: Teaching Preparation",
            "duration": "Pre-University",
            "topics": [
                "Understand learning methods",
                "Practice lesson planning",
                "Develop classroom communication",
                "Learn educational technology"
            ]
        },
        {
            "phase": "Phase 3: Teaching Qualification",
            "duration": "Professional Training",
            "topics": [
                "Complete a recognized teaching qualification",
                "Study educational psychology",
                "Complete teaching practice",
                "Learn assessment methods"
            ]
        },
        {
            "phase": "Phase 4: Teaching Career",
            "duration": "Ongoing",
            "topics": [
                "Develop classroom management",
                "Create learning resources",
                "Use digital education tools",
                "Continue professional learning"
            ]
        }
    ],

    "entrepreneur": [
        {
            "phase": "Phase 1: Business Foundations",
            "duration": "Weeks 1–4",
            "topics": [
                "Business fundamentals",
                "Communication",
                "Problem identification",
                "Financial literacy"
            ]
        },
        {
            "phase": "Phase 2: Business Planning",
            "duration": "Weeks 5–8",
            "topics": [
                "Market research",
                "Customer needs",
                "Business model development",
                "Basic budgeting"
            ]
        },
        {
            "phase": "Phase 3: Business Development",
            "duration": "Weeks 9–12",
            "topics": [
                "Marketing strategy",
                "Product or service planning",
                "Digital business tools",
                "Business risk awareness"
            ]
        },
        {
            "phase": "Phase 4: Practical Experience",
            "duration": "Ongoing",
            "topics": [
                "Develop a business plan",
                "Test ideas responsibly",
                "Learn from feedback",
                "Improve business skills"
            ]
        }
    ]
}


# =====================================================
# ROADMAP SELECTION FUNCTION
# =====================================================

def get_roadmap_for_career(career, field):

    career_name = str(career).lower()
    field_name = str(field).strip()

    if "mlops" in career_name:
        return SPECIAL_ROADMAPS["mlops"]

    if "devops" in career_name:
        return SPECIAL_ROADMAPS["devops"]

    if "cybersecurity" in career_name:
        return SPECIAL_ROADMAPS["cybersecurity"]

    if "data scientist" in career_name:
        return SPECIAL_ROADMAPS["data scientist"]

    if "software engineer" in career_name:
        return SPECIAL_ROADMAPS["software engineer"]

    if "doctor" in career_name or "surgeon" in career_name:
        return SPECIAL_ROADMAPS["doctor"]

    if "lawyer" in career_name:
        return SPECIAL_ROADMAPS["lawyer"]

    if "teacher" in career_name:
        return SPECIAL_ROADMAPS["teacher"]

    if "entrepreneur" in career_name:
        return SPECIAL_ROADMAPS["entrepreneur"]

    if field_name in ROADMAPS:
        return ROADMAPS[field_name]

    return ROADMAPS["Technology"]


# =====================================================
# PDF REPORT GENERATOR
# =====================================================

def create_career_pdf():

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    story = []

    def add_text(text, style="BodyText"):

        safe_text = escape(str(text))
        safe_text = safe_text.replace("\n", "<br/>")

        story.append(
            Paragraph(safe_text, styles[style])
        )

        story.append(Spacer(1, 8))

    story.append(
        Paragraph(
            "CareerAI - Personalized Career Report",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 20))

    add_text("Student Profile", "Heading2")

    add_text(
        "Education: " +
        str(st.session_state["education"])
    )

    add_text(
        "Interests: " +
        ", ".join(st.session_state["interests"])
    )

    add_text(
        "Skills: " +
        ", ".join(st.session_state["skills"])
    )

    story.append(Spacer(1, 12))

    add_text("Career Recommendations", "Heading2")

    recommendations = (
        st.session_state["recommendations"] or []
    )

    for index, career in enumerate(
        recommendations,
        start=1
    ):

        add_text(
            f'{index}. {career["career"]} '
            f'- {career["score"]}% Match',
            "Heading3"
        )

        add_text(career["description"])

        add_text("Field: " + career["field"])

        add_text("Study Path: " + career["study_path"])

        add_text(
            "Matched Skills: " +
            ", ".join(career["matched_skills"])
        )

        add_text(
            "Missing Skills: " +
            ", ".join(career["missing_skills"])
        )

    guidance = st.session_state["guidance"]

    if guidance:

        story.append(Spacer(1, 12))

        add_text("AI Career Guidance", "Heading2")

        for line in str(guidance).splitlines():

            if line.strip():
                add_text(line)

    story.append(Spacer(1, 20))

    add_text("Generated by CareerAI | 2026")

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("🎓 CareerAI")

st.sidebar.caption(
    "AI-Powered Career Intelligence Platform"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Career Analyzer",
        "Career Dashboard",
        "Career Explorer",
        "AI Career Guidance",
        "Learning Roadmap"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Explore careers, discover your strengths "
    "and plan your future."
)

st.sidebar.caption(
    "CareerAI | Version 2.0"
)


# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to CareerAI 🎓</h1>
        <p>
        Explore career opportunities, analyze your skills,
        discover personalized learning pathways and plan
        your professional future with AI-powered guidance.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.header("Your Career Journey Starts Here")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
            '<div class="metric-card">'
            '<h3>🎯 Career Analysis</h3>'
            '<p>Discover careers matching your profile.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            '<div class="metric-card">'
            '<h3>🤖 AI Guidance</h3>'
            '<p>Get personalized career guidance.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            '<div class="metric-card">'
            '<h3>📚 Learning Roadmap</h3>'
            '<p>Explore career-specific learning paths.</p>'
            '</div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("Explore Career Fields")

    try:

        career_data = load_careers()

        field_count = career_data["field"].nunique()

        career_count = len(career_data)

        col1, col2 = st.columns(2)

        col1.metric(
            "Available Careers",
            career_count
        )

        col2.metric(
            "Career Fields",
            field_count
        )

    except Exception as error:

        st.error("Unable to load career database.")
        st.caption(str(error))

    st.divider()

    st.subheader("Project Overview")

    st.write(
        "CareerAI is an AI-powered educational career "
        "intelligence platform designed to help students "
        "explore different career paths based on their "
        "education, interests and skills."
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


# =====================================================
# CAREER ANALYZER
# =====================================================

elif page == "Career Analyzer":

    st.title("🎯 Career Analyzer")

    st.write(
        "Enter your educational profile, interests "
        "and current skills to discover suitable careers."
    )

    st.divider()

    education_options = [
        "Ordinary Level",
        "Advanced Level",
        "Diploma",
        "Undergraduate",
        "Graduate"
    ]

    default_education = st.session_state["education"]

    education_index = (
        education_options.index(default_education)
        if default_education in education_options
        else 0
    )

    education = st.selectbox(
        "Education Level",
        education_options,
        index=education_index
    )

    interest_options = [
        "Technology",
        "Mathematics",
        "Science",
        "Business",
        "Healthcare",
        "Education",
        "Creative Design",
        "Engineering",
        "Agriculture"
    ]

    interests = st.multiselect(
        "Your Interests",
        interest_options,
        default=[
            item for item in st.session_state["interests"]
            if item in interest_options
        ]
    )

    all_skills = [
        "Python",
        "Java",
        "Kotlin",
        "Programming",
        "HTML",
        "CSS",
        "JavaScript",
        "Mathematics",
        "Machine Learning",
        "Deep Learning",
        "Data Analysis",
        "Linux",
        "Cloud",
        "Git",
        "Docker",
        "Networking",
        "Security",
        "SQL",
        "Database Management",
        "Communication",
        "Problem Solving",
        "Creativity",
        "Design",
        "Statistics",
        "Biology",
        "Chemistry",
        "Physics",
        "Science",
        "Leadership",
        "Accounting",
        "Business Management",
        "Research",
        "Critical Thinking",
        "Writing",
        "Languages",
        "Marketing",
        "Photography",
        "Teamwork",
        "Customer Service",
        "Agriculture"
    ]

    skills = st.multiselect(
        "Your Current Skills",
        all_skills,
        default=[
            item for item in st.session_state["skills"]
            if item in all_skills
        ]
    )

    st.caption(
        "Select the skills you currently know. "
        "You can select multiple skills."
    )

    if st.button(
        "Analyze My Career",
        type="primary",
        use_container_width=True
    ):

        if not skills and not interests:

            st.warning(
                "Please select at least one skill or interest."
            )

        else:

            try:

                with st.spinner(
                    "Analyzing your career profile..."
                ):

                    recommendations = get_career_recommendations(
                        skills=skills,
                        interests=interests,
                        education=education
                    )

                    st.session_state["recommendations"] = (
                        recommendations
                    )

                    st.session_state["education"] = education

                    st.session_state["interests"] = interests

                    st.session_state["skills"] = skills

                    st.session_state["guidance"] = None

                    st.session_state["selected_roadmap"] = None

                st.success(
                    "Career analysis completed successfully!"
                )

                st.info(
                    "Open Career Dashboard to view your recommendations."
                )

            except Exception as error:

                st.error(
                    "Unable to analyze your career profile."
                )

                st.exception(error)


# =====================================================
# CAREER DASHBOARD
# =====================================================

elif page == "Career Dashboard":

    st.title("📊 Career Dashboard")

    recommendations = st.session_state["recommendations"]

    if not recommendations:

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
            recommendations[:15],
            start=1
        ):

            with st.expander(
                f'{index}. {career["career"]} '
                f'- {career["score"]}% Match'
            ):

                st.write(career["description"])

                st.write("Field:", career["field"])

                st.write(
                    "Education:",
                    career["education"]
                )

                st.write(
                    "Study Path:",
                    career["study_path"]
                )

                st.write(
                    "Required Skills:",
                    ", ".join(career["required_skills"])
                )

                st.write(
                    "Matched Skills:",
                    ", ".join(career["matched_skills"])
                )

                st.write(
                    "Missing Skills:",
                    ", ".join(career["missing_skills"])
                )

        st.divider()

        st.subheader("Career Comparison Table")

        comparison_data = []

        for career in recommendations:

            comparison_data.append({

                "Career": career["career"],

                "Field": career["field"],

                "Match Score": career["score"],

                "Education": career["education"],

                "Study Path": career["study_path"]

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
            "Matching scores are based on selected skills "
            "and interests. They are not predictions of "
            "future career success."
        )


# =====================================================
# CAREER EXPLORER
# =====================================================

elif page == "Career Explorer":

    st.title("🌍 Career Explorer")

    st.write(
        "Explore careers across different professional fields."
    )

    try:

        career_data = load_careers()

        available_fields = sorted(
            career_data["field"].unique().tolist()
        )

        selected_field = st.selectbox(
            "Select Career Field",
            ["All Fields"] + available_fields
        )

        if selected_field == "All Fields":

            filtered_data = career_data

        else:

            filtered_data = career_data[
                career_data["field"] == selected_field
            ]

        search_text = st.text_input(
            "Search Career",
            placeholder="Example: Software Engineer"
        )

        if search_text:

            filtered_data = filtered_data[
                filtered_data["career"].str.contains(
                    search_text,
                    case=False,
                    na=False
                )
            ]

        st.write(
            f"Found {len(filtered_data)} careers."
        )

        for _, career in filtered_data.iterrows():

            with st.expander(
                f'💼 {career["career"]} — {career["field"]}'
            ):

                st.write(career["description"])

                st.write(
                    "**Education:**",
                    career["education"]
                )

                st.write(
                    "**Study Path:**",
                    career["study_path"]
                )

                st.write(
                    "**Required Skills:**",
                    ", ".join(
                        str(career["skills"]).split("|")
                    )
                )

                st.write(
                    "**Related Interests:**",
                    ", ".join(
                        str(career["interests"]).split("|")
                    )
                )

    except Exception as error:

        st.error("Unable to load Career Explorer.")

        st.exception(error)


# =====================================================
# AI CAREER GUIDANCE
# =====================================================

elif page == "AI Career Guidance":

    st.title("🤖 AI Career Guidance")

    st.write(
        "Get personalized educational and career guidance "
        "powered by Gemini AI."
    )

    recommendations = st.session_state["recommendations"]

    if not recommendations:

        st.info(
            "Please complete Career Analyzer first."
        )

    else:

        if st.button(
            "Generate AI Career Guidance",
            type="primary",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "Gemini AI is preparing your personalized report..."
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

            st.divider()

            try:

                pdf_file = create_career_pdf()

                st.download_button(
                    label="📄 Download Career Report (PDF)",
                    data=pdf_file,
                    file_name="CareerAI_Career_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as error:

                st.error(
                    "Unable to create PDF report."
                )

                st.caption(str(error))


# =====================================================
# LEARNING ROADMAP
# =====================================================

elif page == "Learning Roadmap":

    st.title("📚 Personalized Learning Roadmap")

    st.write(
        "Choose a recommended career to explore its "
        "personalized learning pathway."
    )

    recommendations = st.session_state["recommendations"]

    if not recommendations:

        st.info(
            "Please complete Career Analyzer first "
            "to generate your personalized roadmap."
        )

    else:

        career_options = [
            item["career"]
            for item in recommendations
        ]

        selected_career = st.selectbox(
            "Choose Your Career",
            career_options
        )

        selected_details = next(
            item for item in recommendations
            if item["career"] == selected_career
        )

        selected_field = selected_details["field"]

        roadmap = get_roadmap_for_career(
            selected_career,
            selected_field
        )

        st.divider()

        st.subheader(
            f"🎯 {selected_career}"
        )

        st.write(
            selected_details["description"]
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Career Match",
                f'{selected_details["score"]}%'
            )

        with col2:

            st.metric(
                "Career Field",
                selected_field
            )

        st.divider()

        st.subheader("Recommended Education")

        st.info(
            selected_details["education"]
        )

        st.subheader("Recommended Study Path")

        st.write(
            selected_details["study_path"]
        )

        st.subheader("Skills to Develop")

        required_skills = selected_details["required_skills"]

        matched_skills = selected_details["matched_skills"]

        missing_skills = selected_details["missing_skills"]

        st.write("**Skills you already selected:**")

        if matched_skills:

            st.write(", ".join(matched_skills))

        else:

            st.write("No matching skills selected yet.")

        st.write("**Skills to work towards:**")

        if missing_skills:

            st.write(", ".join(missing_skills))

        else:

            st.success(
                "All listed career skills are already selected!"
            )

        st.divider()

        st.subheader("Your Career Learning Journey")

        for item in roadmap:

            with st.expander(
                f'{item["phase"]} ({item["duration"]})',
                expanded=True
            ):

                for topic in item["topics"]:

                    st.write(f"• {topic}")

        st.divider()

        st.info(
            "This roadmap is an educational starting point. "
            "Professional qualifications, licensing and entry "
            "requirements vary by country and institution. "
            "Check the relevant official requirements before "
            "making education or career decisions."
        )


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
CareerAI | AI-Powered Career Intelligence Platform
<br>
Built with Python, Streamlit and Gemini AI
<br>
2026
</div>
""", unsafe_allow_html=True)