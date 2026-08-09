
import re


# ==========================================
# SKILL DATABASE
# ==========================================

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "typescript",
    "html",
    "css",
    "react",
    "node.js",
    "flask",
    "django",
    "sql",
    "mysql",
    "mongodb",
    "git",
    "github",
    "docker",
    "aws",
    "azure",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data science",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "power bi",
    "tableau",
    "excel",
]


# ==========================================
# EXTRACT SKILLS
# ==========================================

def extract_skills(text):

    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return sorted(found_skills)


# ==========================================
# EXTRACT EMAIL
# ==========================================

def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return None


# ==========================================
# EXTRACT PHONE
# ==========================================

def extract_phone(text):

    pattern = r"(?:\+91[\s-]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return None


# ==========================================
# EXPERIENCE DETECTION
# ==========================================

def analyze_experience(text):

    text_lower = text.lower()

    experience_keywords = [
        "experience",
        "work experience",
        "professional experience",
        "internship",
        "intern",
        "worked at",
        "employment"
    ]

    found = []

    for keyword in experience_keywords:

        if keyword in text_lower:

            found.append(keyword)

    return list(dict.fromkeys(found))


# ==========================================
# EDUCATION DETECTION
# ==========================================

def analyze_education(text):

    text_lower = text.lower()

    education_keywords = [
        "education",
        "bachelor",
        "b.tech",
        "b.e",
        "be ",
        "bsc",
        "b.sc",
        "master",
        "m.tech",
        "m.e",
        "mca",
        "mba",
        "diploma",
        "hsc",
        "ssc",
        "12th",
        "10th"
    ]

    found = []

    for keyword in education_keywords:

        if keyword in text_lower:

            found.append(keyword)

    return list(dict.fromkeys(found))


# ==========================================
# PROJECT DETECTION
# ==========================================

def analyze_projects(text):

    text_lower = text.lower()

    project_keywords = [
        "project",
        "projects",
        "developed",
        "built",
        "created",
        "implemented",
        "application",
        "system"
    ]

    found = []

    for keyword in project_keywords:

        if keyword in text_lower:

            found.append(keyword)

    return list(dict.fromkeys(found))


# ==========================================
# RESUME SCORE
# ==========================================

def calculate_score(
    skills,
    experience,
    education,
    projects
):

    score = 0


    # Skills
    if len(skills) >= 8:
        score += 30

    elif len(skills) >= 5:
        score += 22

    elif len(skills) >= 3:
        score += 15

    elif len(skills) > 0:
        score += 8


    # Experience
    if len(experience) >= 2:
        score += 25

    elif len(experience) == 1:
        score += 15


    # Education
    if len(education) >= 2:
        score += 20

    elif len(education) == 1:
        score += 15


    # Projects
    if len(projects) >= 3:
        score += 25

    elif len(projects) >= 1:
        score += 15


    return min(score, 100)


# ==========================================
# STRENGTHS
# ==========================================

def generate_strengths(
    skills,
    experience,
    education,
    projects
):

    strengths = []

    if len(skills) >= 5:
        strengths.append(
            "Good technical skill coverage"
        )

    if experience:
        strengths.append(
            "Work or internship experience detected"
        )

    if education:
        strengths.append(
            "Education information detected"
        )

    if projects:
        strengths.append(
            "Project experience detected"
        )

    if not strengths:

        strengths.append(
            "Resume contains basic information"
        )

    return strengths


# ==========================================
# WEAK AREAS
# ==========================================

def generate_weak_areas(
    skills,
    experience,
    education,
    projects
):

    weaknesses = []

    if len(skills) < 5:
        weaknesses.append(
            "Add more relevant technical skills"
        )

    if not experience:
        weaknesses.append(
            "Add internship or work experience"
        )

    if not education:
        weaknesses.append(
            "Add clear education details"
        )

    if not projects:
        weaknesses.append(
            "Add practical projects"
        )

    return weaknesses


# ==========================================
# RECOMMENDATIONS
# ==========================================

def generate_recommendations(
    skills,
    experience,
    education,
    projects
):

    recommendations = []

    if len(skills) < 5:

        recommendations.append(
            "Include relevant technical skills "
            "used in your projects or coursework."
        )

    if not experience:

        recommendations.append(
            "Add internships, freelance work, "
            "or practical experience if available."
        )

    if not projects:

        recommendations.append(
            "Add 2-3 strong projects with "
            "technologies and your contribution."
        )

    if not education:

        recommendations.append(
            "Clearly mention your educational qualifications."
        )

    if not recommendations:

        recommendations.append(
            "Resume structure looks good. "
            "Continue improving measurable achievements."
        )

    return recommendations


# ==========================================
# COMPLETE ANALYSIS
# ==========================================

def analyze_resume(text):

    skills = extract_skills(text)

    experience = analyze_experience(text)

    education = analyze_education(text)

    projects = analyze_projects(text)


    score = calculate_score(
        skills,
        experience,
        education,
        projects
    )


    strengths = generate_strengths(
        skills,
        experience,
        education,
        projects
    )


    weaknesses = generate_weak_areas(
        skills,
        experience,
        education,
        projects
    )


    recommendations = generate_recommendations(
        skills,
        experience,
        education,
        projects
    )


    return {

        "score": score,

        "skills": skills,

        "experience": experience,

        "education": education,

        "projects": projects,

        "strengths": strengths,

        "weaknesses": weaknesses,

        "recommendations": recommendations
    }


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    sample_resume = """
    John Doe

    Email: john@example.com

    Education:
    B.Tech Computer Engineering

    Skills:
    Python, Java, SQL, HTML, CSS,
    Machine Learning, Pandas, NumPy

    Experience:
    Python Developer Intern

    Projects:
    AI Resume Analyzer
    Machine Learning Prediction System
    """

    result = analyze_resume(
        sample_resume
    )


    print("\n======================================")
    print("       RESUME ANALYSIS")
    print("======================================")

    print(
        "\nResume Score:",
        result["score"],
        "/ 100"
    )

    print(
        "\nSkills:",
        ", ".join(result["skills"])
    )

    print(
        "\nExperience:",
        result["experience"]
    )

    print(
        "\nEducation:",
        result["education"]
    )

    print(
        "\nProjects:",
        result["projects"]
    )

    print("\nStrengths:")

    for item in result["strengths"]:
        print("-", item)

    print("\nWeak Areas:")

    for item in result["weaknesses"]:
        print("-", item)

    print("\nRecommendations:")

    for item in result["recommendations"]:
        print("-", item)