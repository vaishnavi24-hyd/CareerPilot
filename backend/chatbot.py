from ollama_client import ask_llama


def career_chat(
    user_question,
    resume_text=""
):

    prompt = f"""
    You are an expert AI Career Coach.

    Use the resume context below
    to answer the user's question.

    Resume:
    {resume_text}

    User Question:
    {user_question}

    Give practical,
    personalized,
    career-focused advice.
    """

    response = ask_llama(
        prompt
    )

    return response