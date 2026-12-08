def validate_research_question(
    question: str,
    max_length: int = 5000,
) -> str:
    if not isinstance(question, str):
        raise ValueError("问题必须是字符串")
    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty")

    if len(question) > max_length:
        raise ValueError("Question is too long")

    if "\x00" in question:
        raise ValueError("Question contains invalid characters")

    return question
