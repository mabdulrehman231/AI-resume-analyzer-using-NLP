import streamlit as st
from resume_parser import extract_resume_text
from skills_extractor import extract_skills
from semantic_model import semantic_similarity

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and compare it with a job description.")

# ---------------- LOAD SKILLS DATABASE ----------------
try:
    with open("data/skills_list.txt", "r", encoding="utf-8") as file:
        skills_db = [skill.strip().lower() for skill in file.readlines()]
except:
    skills_db = [
        "python",
        "sql",
        "fastapi",
        "machine learning",
        "deep learning",
        "nlp",
        "flask",
        "django",
        "oop concepts",
        "data science",
        "react",
        "nodejs",
        "docker",
        "aws"
    ]

# ---------------- FILE UPLOAD ----------------
uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

# ---------------- JOB DESCRIPTION ----------------
job_description = st.text_area(
    "Paste Job Description",
    height=200
)

# ---------------- MAIN LOGIC ----------------
if uploaded_file is not None and job_description:

    # Extract Resume Text
    resume_text = extract_resume_text(uploaded_file)

    # Extract Skills
    resume_skills = extract_skills(resume_text, skills_db)
    jd_skills = extract_skills(job_description, skills_db)

    # Matched & Missing Skills
    matched_skills = list(set(resume_skills) & set(jd_skills))
    missing_skills = list(set(jd_skills) - set(resume_skills))

    # Skill Match Score
    if len(jd_skills) > 0:
        skill_score = (len(matched_skills) / len(jd_skills)) * 100
    else:
        skill_score = 0

    # Semantic Similarity Score
    semantic_score = semantic_similarity(
        resume_text,
        job_description
    ) * 100

    # Final Score
    final_score = (skill_score * 0.7) + (semantic_score * 0.3)

    # ---------------- DISPLAY RESULTS ----------------
    st.subheader(f"🎯 Final Match Score: {round(final_score, 2)}%")

    # Progress Bar
    st.progress(min(int(final_score), 100))

    # Matched Skills
    st.success("Matched Skills")
    st.write(matched_skills)

    # Missing Skills
    st.error("Missing Skills")
    st.write(missing_skills)

    # Debug Section
    with st.expander("🔍 Debug Information"):
        st.write("Resume Skills:", resume_skills)
        st.write("JD Skills:", jd_skills)

        st.write("Skill Match Score:", round(skill_score, 2))
        st.write("Semantic Score:", round(semantic_score, 2))

        st.write("Extracted Resume Text:")
        st.write(resume_text[:3000])

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Built with Streamlit + NLP + Sentence Transformers")