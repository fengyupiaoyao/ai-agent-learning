from app.research.schemas import (
    Evidence,
    Source,
)


class SourceTracker:
    def _source_key(
        self,
        evidence: Evidence,
    ) -> tuple:
        if evidence.source_type == "web":
            return (
                "web",
                evidence.source_url,
            )
        return (
            "knowledge",
            evidence.document_id,
            evidence.page,
            evidence.filename,
        )

    def track(
        self,
        evidences: list[Evidence],
    ) -> tuple[list[Evidence], list[Source]]:
        source_mapping = {}

        sources = []

        tracked_evidences = []

        for evidence in evidences:
            key = self._source_key(
                evidence,
            )

            if key not in source_mapping:
                citation_id = (
                    f"S{len(sources) + 1}"
                )
                source_mapping[key] = citation_id

                source = Source(
                    citation_id=citation_id,
                    source_type=evidence.source_type,
                    title=evidence.source_title,
                    url=evidence.source_url,
                    document_id=evidence.document_id,
                    filename=evidence.filename,
                    page=evidence.page,
                )
                sources.append(source)

            citation_id = source_mapping[key]

            tracked_evidence = evidence.model_copy(
                update={
                    "citation_id": citation_id
                }
            )

            tracked_evidences.append(
                tracked_evidence
            )

        return tracked_evidences, sources
