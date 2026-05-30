from ollama_client import ask_llama


def generate_career_roadmap(
    resume_text,
    skills
):

    prompt = f"""
    You are an expert AI Career Mentor.

    Analyze this resume and skills.

    Create a detailed 3-month career roadmap.

    Include:

    1. Best target career role
    2. Missing skills
    3. Month-by-month roadmap
    4. Recommended projects
    5. Certifications
    6. Interview preparation tips
    7. Career growth advice

    Resume:
    {resume_text}

    Skills:
    {skills}
    """

    response = ask_llama(
        prompt
    )

    return response