import json

from app.research.evidence_aggregator import (
    EvidenceAggregator,
)


def test_aggregate_evidence():

    research_results = [
        {
            "step_id": "step_1",
            "tool": "web_search",
            "result": json.dumps({
                "results": [
                    {
                        "title": "Agent Introduction",
                        "url": "https://example.com/agent",
                        "content": "AI Agent can execute tasks.",
                        "score": 0.95,
                    },
                    {
                        "title": "Agent Introduction",
                        "url": "https://example.com/agent",
                        "content": "AI Agent can execute tasks.",
                        "score": 0.95,
                    },
                ]
            }),
        }
    ]

    aggregator = EvidenceAggregator()

    collection = aggregator.aggregate(
        research_results
    )

    assert len(collection.evidences) == 1

    assert len(collection.sources) == 1

    assert (
        collection.evidences[0].citation_id
        == "S1"
    )
