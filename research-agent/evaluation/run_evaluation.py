import json
from pathlib import Path
from sqlite3 import DatabaseError

from evaluators.retrieval_evaluator import (
    recall_at_k,
    precision_at_k,
)

from evaluators.citation_evaluator import (
    citation_validity,
)

from evaluators.answer_evaluator import (
    keyword_coverage,
)

DATASET_PATH = Path(
    "evaluation/datasets/research_dataset.jsonl"
)

RESULT_PATH = Path(
    "evaluation/experiments/results/latest.json"
)


def load_dataset():
    with open(DATASET_PATH, encoding="utf-8") as f:
        return [
            json.loads(line)
            for line in f
            if line.strip()
        ]


def evaluate_case(case, agent_result):
    retrieved_ids = agent_result["retrieved_ids"]

    answer = agent_result["answer"]

    citations = agent_result["citations"]

    expected_ids = case["expected_source_ids"]

    known_ids = set(
        agent_result["known_source_ids"]
    )

    return {
        "case_id": case["id"],
        "retrieval_recall": recall_at_k(
            retrieved_ids,
            expected_ids
        ),
        "retrieval_precision": precision_at_k(
            retrieved_ids,
            expected_ids,
        ),

        "keyword_coverage": keyword_coverage(
            answer,
            case["expected_keywords"],
        ),

        "citation_validity": citation_validity(
            citations,
            known_ids,
        ),
    }


def main():
    dataset = load_dataset()

    results = []

    for case in dataset:
        # 替换为你的真实 Agent 调用。
        # 建议统一返回结构化结果：
        #
        # {
        #     "answer": "...",
        #     "retrieved_ids": [],
        #     "citations": [],
        #     "known_source_ids": []
        # }

        agent_result = run_research_agent(
            case["question"]
        )

        result = evaluate_case(
            case,
            agent_result,
        )

        results.append(result)

    metric_names = [
        "retrieval_recall",
        "retrieval_precision",
        "keyword_coverage",
        "citation_validity",
    ]

    summary = {}

    for metric in metric_names:
        values = [
            item[metric] for item in results
        ]

        summary[metric] = (
            sum(values) / len(values)
            if values else 0
        )

    report = {
        "total_cases": len(results),
        "summary": summary,
        "details": results,
    }

    RESULT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    RESULT_PATH.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print(json.dumps(
        report,
        ensure_ascii=False,
        indent=2,
    ))


if __name__ == "__main__":
    main()
