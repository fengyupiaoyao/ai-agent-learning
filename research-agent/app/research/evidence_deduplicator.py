import hashlib
import re

from app.research.schemas import Evidence


class EvidenceDeduplicator:
    def _normalize(
        self,
        text: str,
    ) -> str:
        text = text.lower()

        text = re.sub(
            r"\s+",
            " ",
            text,
        )

        return text.strip()

    def _fingerprint(
        self,
        evidence: Evidence,
    ) -> str:
        normalized = self._normalize(
            evidence.content,
        )

        raw = (
            f"{evidence.source_type}:"
            f"{normalized}"
        )

        return hashlib.sha256(
            raw.encode("utf-8")
        ).hexdigest()

    def deduplicate(
        self,
        evidences: list[Evidence],
    ) -> list[Evidence]:
        seen = {}

        unique = []

        for evidence in evidences:
            fingerprint = self._fingerprint(
                evidence,
            )

            if fingerprint in seen:
                continue

            seen[fingerprint] = True

            unique.append(evidence)
        return unique
