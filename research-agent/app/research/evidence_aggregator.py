from app.research.evidence_extractor import (
    EvidenceExtractor,
)

from app.research.evidence_deduplicator import (
    EvidenceDeduplicator,
)

from app.research.source_tracker import (
    SourceTracker,
)

from app.research.schemas import (
    EvidenceCollection,
)


class EvidenceAggregator:
    def __init__(self):
        self.extractor = EvidenceExtractor()
        self.deduplicator = EvidenceDeduplicator()
        self.source_tracker = SourceTracker()

    def aggregate(
        self,
        research_results: list[dict],
    ) -> EvidenceCollection:

        evidences = self.extractor.extract(research_results)

        evidences = self.deduplicator.deduplicate(evidences)

        evidences, sources = self.source_tracker.track(evidences)

        return EvidenceCollection(
            evidences=evidences,
            sources=sources,
        )
