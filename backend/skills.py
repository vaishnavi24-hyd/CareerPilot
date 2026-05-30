SKILLS_DB = [
    "Python",
    "Java",
    "JavaScript",
    "SQL",
    "React",
    "Next.js",
    "FastAPI",
    "Node.js",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "LangChain",
    "CrewAI",
    "Ollama",
    "Docker",
    "Git",
    "GitHub",
    "MongoDB",
    "PostgreSQL",
    "ChromaDB",
    "HTML",
    "CSS"
]

def extract_skills(resume_text):

    found_skills = []

    resume_text_lower = resume_text.lower()

    for skill in SKILLS_DB:

        if skill.lower() in resume_text_lower:
            found_skills.append(skill)

    return found_skills