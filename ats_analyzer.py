
import re

SKILL_DATABASE = [
    "python", "java", "javascript", "typescript", "c",
    "c++", "c#", "php", "html", "css", "react",
    "angular", "node.js", "express", "streamlit",
    "django", "flask", "wordpress", "bootstrap",
    "mysql", "postgresql", "mongodb", "sqlite",
    "sql", "firebase", "aws", "azure", "docker",
    "git", "github", "machine learning", "deep learning",
    "artificial intelligence", "data analysis",
    "pandas", "numpy", "scikit-learn", "tensorflow",
    "pytorch", "nlp", "power bi", "excel",
    "communication", "leadership", "problem solving",
    "teamwork", "project management"
]

IMPORTANT_SECTIONS = [
    "education",
    "experience",
    "skills",
    "projects",
    "certifications",
    "summary"
]


def normalize_text(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def extract_skills(text):
    text = normalize_text(text)
    found = []

    for skill in SKILL_DATABASE:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found.append(skill)

    return sorted(set(found))


def extract_sections(text):
    text = normalize_text(text)
    return [
        section for section in IMPORTANT_SECTIONS
        if re.search(r"\b" + re.escape(section) + r"\b", text)
    ]


def analyze_ats(resume_text, job_description):

    resume = normalize_text(resume_text)
    job = normalize_text(job_description)

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Skill matching score
    if job_skills:
        skill_score = (
            len(matched_skills) / len(job_skills)
        ) * 50
    else:
        skill_score = 25

    # Important resume sections score
    sections = extract_sections(resume_text)

    section_score = (
        len(sections) / len(IMPORTANT_SECTIONS)
    ) * 25

    # Keyword matching score
    job_words = set(re.findall(r"\b[a-zA-Z]{3,}\b", job))
    resume_words = set(re.findall(r"\b[a-zA-Z]{3,}\b", resume))

    if job_words:
        keyword_score = (
            len(job_words & resume_words) / len(job_words)
        ) * 25
    else:
        keyword_score = 0

    total_score = round(
        skill_score + section_score + keyword_score
    )

    total_score = min(100, max(0, total_score))

    return {
        "ats_score": total_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "sections_found": sections,
        "skill_score": round(skill_score, 2),
        "section_score": round(section_score, 2),
        "keyword_score": round(keyword_score, 2)
    }
