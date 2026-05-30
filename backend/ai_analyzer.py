from ollama_client import ask_llama

def analyze_resume_with_ai(resume_text):

    prompt = f"""
    Analyze the following resume.

    Provide:

    1. Professional summary
    2. Top strengths
    3. Weaknesses
    4. Suggested improvements
    5. Best career roles
    6. ATS improvement tips

    Resume:
    {resume_text}
    """

    response = ask_llama(prompt)

    return response