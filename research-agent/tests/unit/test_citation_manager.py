import pytest

from app.research.citation_manager import (
    CitationManager,
)

from app.research.schemas import (
    Evidence,
    ResearchReport,
    ReportSection,
    Source,
)


def test_invalid_evidence_id():

    report = ResearchReport(
        title="Test",
        executive_summary="Summary",
        sections=[
            ReportSection(
                title="Section 1",
                content="Content",
                evidence_ids=["E999"],
            )
        ],
        conclusion="Conclusion",
    )

    evidences = [
        Evidence(
            evidence_id="E1",
            source_type="web",
            source_title="Example",
            source_url="https://example.com",
            content="Example content",
            citation_id="S1",
        )
    ]

    manager = CitationManager()

    with pytest.raises(ValueError):

        manager.validate(
            report,
            evidences,
        )


def test_valid_evidence_id():

    report = ResearchReport(
        title="Test",
        executive_summary="Summary",
        sections=[
            ReportSection(
                title="Section 1",
                content="Content",
                evidence_ids=["E1"],
            )
        ],
        conclusion="Conclusion",
    )

    evidences = [
        Evidence(
            evidence_id="E1",
            source_type="web",
            source_title="Example",
            source_url="https://example.com",
            content="Example content",
            citation_id="S1",
        )
    ]

    sources = [
        Source(
            citation_id="S1",
            source_type="web",
            title="Example",
            url="https://example.com",
        )
    ]

    manager = CitationManager()

    result = manager.render(
        report,
        evidences,
        sources,
    )

    assert "[S1]" in result

    assert "https://example.com" in result
