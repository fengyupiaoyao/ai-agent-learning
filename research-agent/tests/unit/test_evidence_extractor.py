import json

from app.research.evidence_extractor import (
    EvidenceExtractor,
)


def test_extract_web_evidence():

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
                    }
                ]
            }),
        }
    ]

    extractor = EvidenceExtractor()

    evidences = extractor.extract(
        research_results
    )

    assert len(evidences) == 1

    assert evidences[0].source_type == "web"

    assert evidences[0].source_url == (
        "https://example.com/agent"
    )

    assert evidences[0].content == (
        "AI Agent can execute tasks."
    )
