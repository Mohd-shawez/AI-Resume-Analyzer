
import streamlit as st
import plotly.graph_objects as go

from config import (
    APP_NAME,
    APP_VERSION,
    MAX_FILE_SIZE_MB
)

from modules.resume_parser import extract_resume_text
from modules.ats_analyzer import analyze_ats
from modules.ai_analyzer import analyze_resume_with_ai
from modules.report_generator import generate_pdf_report


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM CSS ----------------

def load_css():
    try:
        with open("assets/style.css", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        st.warning("CSS file not found.")


load_css()


# ---------------- SESSION STATE ----------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None


# ---------------- HELPER FUNCTIONS ----------------

def display_list(title, items, empty_message):
    st.markdown(f"### {title}")

    if items:
        for item in items:
            st.markdown(f"- {item}")
    else:
        st.info(empty_message)


def display_results(ats, ai):

    st.markdown("---")
    st.markdown("## 📊 Resume Analysis Results")

    # ATS score
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "ATS Compatibility",
        f"{ats['ats_score']}/100"
    )

    col2.metric(
        "Matched Skills",
        len(ats["matched_skills"])
    )

    col3.metric(
        "Missing Skills",
        len(ats["missing_skills"])
    )

    # Score gauge
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=ats["ats_score"],
        title={"text": "Estimated ATS Score"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#4f46e5"},
            "steps": [
                {"range": [0, 40], "color": "#fee2e2"},
                {"range": [40, 70], "color": "#fef3c7"},
                {"range": [70, 100], "color": "#dcfce7"}
            ]
        }
    ))

    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

    # Score breakdown
    st.markdown("### Score Breakdown")

    breakdown = {
        "Skills": ats["skill_score"],
        "Sections": ats["section_score"],
        "Keywords": ats["keyword_score"]
    }

    st.bar_chart(breakdown)

    # Skills
    st.markdown("---")
    left, right = st.columns(2)

    with left:
        display_list(
            "✅ Matched Skills",
            ats["matched_skills"],
            "No matching skills found."
        )

    with right:
        display_list(
            "❌ Missing Skills",
            ats["missing_skills"],
            "No missing skills identified."
        )

    st.markdown("---")

    # AI insights
    st.markdown("## 🤖 AI Resume Insights")

    st.markdown("### 👤 Candidate Summary")
    st.write(ai.get("candidate_summary", ""))

    st.markdown("### 📝 Overall Feedback")
    st.write(ai.get("overall_feedback", ""))

    left, right = st.columns(2)

    with left:
        display_list(
            "💪 Strengths",
            ai.get("strengths", []),
            "No strengths provided."
        )

    with right:
        display_list(
            "⚠️ Weaknesses",
            ai.get("weaknesses", []),
            "No weaknesses provided."
        )

    st.markdown("---")

    display_list(
        "🚀 Improvement Suggestions",
        ai.get("improvement_suggestions", []),
        "No suggestions available."
    )

    st.markdown("### ✨ Improved Professional Summary")

    st.info(
        ai.get(
            "summary_rewrite",
            "No rewritten summary available."
        )
    )

    display_list(
        "📚 Recommended Skills",
        ai.get("skill_recommendations", []),
        "No additional skills recommended."
    )

    display_list(
        "🎯 Suggested Interview Questions",
        ai.get("interview_questions", []),
        "No questions generated."
    )

    # Download report
    st.markdown("---")
    st.markdown("## 📥 Download Your Report")

    pdf_data = generate_pdf_report(ats, ai)

    st.download_button(
        label="Download Analysis Report (PDF)",
        data=pdf_data,
        file_name="AI_Resume_Analysis_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 📄 Resume AI")

    st.caption("Smart Resume Intelligence")

    st.markdown("---")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "About Project"
        ]
    )

    st.markdown("---")

    st.caption(f"Version {APP_VERSION}")
    st.caption("Powered by Google Gemini AI")



# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">AI Resume Analyzer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Analyze your resume, discover missing skills, '
        'and improve your job compatibility.'
        '</div>',
        unsafe_allow_html=True
    )

    # ---------------- RESUME UPLOAD ----------------

    st.markdown("### 📤 Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx", "jpg", "jpeg", "png", "webp"],
        help="Upload PDF, DOCX, JPG, JPEG, PNG or WEBP (maximum 10 MB)."
    )

    # ---------------- RESUME PREVIEW ----------------

    if uploaded_file:

        extension = uploaded_file.name.split(".")[-1].lower()

        if extension in ["jpg", "jpeg", "png", "webp"]:
            st.image(
                uploaded_file,
                caption="Uploaded Resume Preview",
                use_container_width=True
            )
        else:
            st.success(f"Resume uploaded: {uploaded_file.name}")

    # ---------------- JOB DESCRIPTION ----------------

    st.markdown("### 💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=200,
        placeholder=(
            "Paste the job requirements, responsibilities "
            "and qualifications..."
        )
    )

    # ---------------- CONSENT ----------------

    consent = st.checkbox(
        "I understand that my resume text will be sent "
        "to Google's Gemini API for AI analysis."
    )

    # ---------------- ANALYZE BUTTON ----------------

    analyze_button = st.button(
        "🚀 Analyze My Resume",
        use_container_width=True
    )

    if analyze_button:

        if not uploaded_file:
            st.error("Please upload your resume.")

        elif uploaded_file.size > MAX_FILE_SIZE_MB * 1024 * 1024:
            st.error(
                f"File size must be below {MAX_FILE_SIZE_MB} MB."
            )

        elif not job_description.strip():
            st.error("Please enter a job description.")

        elif len(job_description.strip()) < 30:
            st.error(
                "Please enter a more detailed job description."
            )

        elif not consent:
            st.error(
                "Please provide consent before AI analysis."
            )

        else:

            try:

                with st.spinner("Extracting resume information..."):
                    uploaded_file.seek(0)
                    resume_text = extract_resume_text(uploaded_file)

                if len(resume_text) < 50:
                    st.error(
                        "The resume contains too little readable text."
                    )

                else:

                    with st.spinner("Calculating ATS compatibility..."):
                        ats_results = analyze_ats(
                            resume_text,
                            job_description
                        )

                    with st.spinner("Gemini AI is analyzing your resume..."):
                        ai_results = analyze_resume_with_ai(
                            resume_text,
                            job_description,
                            ats_results
                        )

                    st.session_state.analysis = {
                        "ats": ats_results,
                        "ai": ai_results
                    }

                    st.success(
                        "Resume analysis completed successfully!"
                    )

            except Exception as e:
                st.error(f"Analysis failed: {e}")

    # ---------------- DISPLAY SAVED ANALYSIS ----------------

    if st.session_state.analysis:

        results = st.session_state.analysis

        display_results(
            results["ats"],
            results["ai"]
        )


# ---------------- ABOUT PAGE ----------------

elif page == "About Project":

    st.title("About AI Resume Analyzer")

    st.write(
        """
        AI Resume Analyzer is an intelligent resume evaluation
        application developed using Python, Streamlit,
        Google Gemini AI and Natural Language Processing.

        The application helps job seekers understand how
        their resumes align with specific job descriptions.

        Features include:

        - Resume text extraction
        - Estimated ATS compatibility scoring
        - Technical skill matching
        - Missing keyword identification
        - AI-powered resume feedback
        - Resume improvement suggestions
        - Downloadable PDF reports
        """
    )

    st.info(
        "This application provides guidance and estimated "
        "compatibility scores. It does not guarantee "
        "shortlisting or employment."
    )
