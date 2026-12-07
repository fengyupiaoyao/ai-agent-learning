
def recall_at_k(
    retrieved_ids: list[str],
    relevant_ids: list[str],
) -> float:
    relevant = set(relevant_ids)

    if not relevant:
        return 0.0

    retrieved = set(retrieved_ids)

    return len(retrieved & relevant) / len(relevant)


def precision_at_k(
    retrieved_ids: list[str],
    relevant_ids: list[str],
) -> float:
    if not retrieved_ids:
        return 0.0

    retrieved = set(retrieved_ids)
    relevant = set(relevant_ids)

    return len(retrieved & relevant) / len(retrieved)
