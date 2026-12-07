def keyword_coverage(
    answer: str,
    expected_keywords: list[str],
) -> float:
    if not expected_keywords:
        return 0.0

    answer_lower = answer.lower()

    matched = sum(
        1
        for keyword in expected_keywords
        if keyword.lower() in answer_lower
    )

    return matched / len(expected_keywords)
