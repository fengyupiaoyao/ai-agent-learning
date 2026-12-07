def citation_validity(
    citations: list[dict],
    known_source_ids: set[str],
) -> float:
    if not citations:
        return 0.0

    valid_count = 0

    for citation in citations:
        source_id = citation.get("source_id")

        if source_id in known_source_ids:
            valid_count += 1
    return valid_count / len(citations)
