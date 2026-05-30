from ollama_client import ask_llama


def generate_interview_questions(
    target_role
):

    prompt = f"""
    You are an expert technical interviewer.

    Generate 10 interview questions
    for the role:

    {target_role}

    Include:

    1. Technical questions
    2. Scenario-based questions
    3. HR questions
    4. Problem-solving questions

    Keep questions practical
    and industry relevant.
    """

    response = ask_llama(
        prompt
    )

    return response


def evaluate_interview_answer(
    question,
    answer
):

    prompt = f"""
    You are an expert interview coach.

    Evaluate this interview answer.

    Question:
    {question}

    Candidate Answer:
    {answer}

    Provide:

    1. Score out of 10
    2. Strengths
    3. Weaknesses
    4. Suggested improvements
    5. Better sample answer

    Be constructive and professional.
    """

    response = ask_llama(
        prompt
    )

    return response