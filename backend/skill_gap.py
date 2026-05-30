from ollama_client import ask_llama


def analyze_skill_gap(
    resume_text,
    target_role
):

    prompt = f"""
    You are an expert AI Career Coach.

    Analyze this resume for the target role:
    {target_role}

    Provide:

    1. Current strengths
    2. Missing skills
    3. Recommended technologies
    4. Learning roadmap
    5. Project suggestions
    6. Interview preparation advice

    Resume:
    {resume_text}
    """

    response = ask_llama(
        prompt
    )

    return response