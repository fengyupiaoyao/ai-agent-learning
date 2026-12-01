from typing import Literal

from pydantic import BaseModel, Field, field_validator


class Evidence(BaseModel):
    """一条来自搜索结果的证据。"""
    evidence_id: str

    step_id: str | None = None

    source_type: Literal[
        "knowledge",
        "web",
    ]

    source_title: str

    source_url: str | None = None

    document_id: str | None = None

    filename: str | None = None

    page: int | None = None

    content: str

    relevance_score: float | None = None

    citation_id: str | None = None


class Source(BaseModel):
    """证据对应的原始来源。"""
    citation_id: str

    source_type: Literal[
        "knowledge",
        "web",
    ]

    title: str

    url: str | None = None

    document_id: str | None = None

    filename: str | None = None

    page: int | None = None


class EvidenceCollection(BaseModel):
    evidences: list[Evidence] = Field(
        default_factory=list
    )

    sources: list[Source] = Field(
        default_factory=list
    )


class ReportSection(BaseModel):
    title: str

    content: str

    evidence_ids: list[str] | str = Field(
        default_factory=list
    )

    @field_validator("evidence_ids", mode="before")
    @classmethod
    def normalize_evidence_ids(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


class ResearchReport(BaseModel):
    title: str

    executive_summary: str

    sections: list[ReportSection]

    conclusion: str = ""

    limitations: list[str] | str = Field(
        default_factory=list
    )

    @field_validator("limitations", mode="before")
    @classmethod
    def normalize_limitations(cls, value):
        if isinstance(value, str):
            return [value] if value.strip() else []
        return value


class FinalResearchResult(BaseModel):
    question: str

    report: str

    evidences: list[Evidence]

    sources: list[Source]

    total_evidence: int

    total_sources: int
