import json
from pathlib import Path


BASELINE = Path(
    "evaluation/experiments/results/baseline.json"
)

CURRENT = Path(
    "evaluation/experiments/results/latest.json"
)


THRESHOLDS = {
    "retrieval_recall": 0.80,
    "retrieval_precision": 0.80,
    "keyword_coverage": 0.80,
    "citation_validity": 0.95,
}


def load(path):
    return json.loads(
        path.read_text(encoding="utf-8")
    )


def compare():

    baseline = load(BASELINE)["summary"]

    current = load(CURRENT)["summary"]

    failed = []

    for metric, threshold in THRESHOLDS.items():

        old = baseline[metric]

        new = current[metric]

        delta = new - old

        print(
            f"{metric}: "
            f"{old:.3f} -> {new:.3f} "
            f"(delta={delta:+.3f})"
        )

        if new < threshold:
            failed.append(
                f"{metric} below threshold"
            )

        if new < old - 0.05:
            failed.append(
                f"{metric} regression detected"
            )

    if failed:
        print("\nREGRESSION DETECTED")

        for item in failed:
            print("-", item)

        return False

    print("\nALL EVALUATIONS PASSED")

    return True


if __name__ == "__main__":

    success = compare()

    if not success:
        raise SystemExit(1)
