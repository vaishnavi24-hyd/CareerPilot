def calculate_ats_score(resume_text, skills):

    score = 0

    strengths = []
    weaknesses = []
    suggestions = []

    # Skill count scoring
    skill_score = min(len(skills) * 3, 30)
    score += skill_score

    if len(skills) >= 8:
        strengths.append("Strong technical skillset")
    else:
        weaknesses.append("Not enough technical skills listed")
        suggestions.append("Add more relevant technical skills")

    # Section checks
    important_sections = [
        "education",
        "projects",
        "skills",
        "experience",
        "certifications"
    ]

    section_score = 0

    lower_text = resume_text.lower()

    for section in important_sections:

        if section in lower_text:
            section_score += 10

    score += section_score

    if section_score >= 40:
        strengths.append("Resume contains important ATS sections")
    else:
        weaknesses.append("Missing important resume sections")
        suggestions.append("Add missing resume sections")

    # Resume length check
    word_count = len(resume_text.split())

    if word_count > 300:
        score += 20
        strengths.append("Good resume content length")
    else:
        weaknesses.append("Resume content too short")
        suggestions.append("Add more project and experience details")

    # Final cap
    if score > 100:
        score = 100

    return {
        "ats_score": score,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "suggestions": suggestions
    }