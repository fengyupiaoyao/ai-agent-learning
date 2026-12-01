import json
from typing import Any

from app.research.schemas import Evidence


class EvidenceExtractor:
    def _parse_result(
        self,
        raw_result: Any,
    ) -> Any:
        if isinstance(raw_result, (dict, list)):
            return raw_result

        if not isinstance(raw_result, str):
            return {}

        try:
            return json.loads(raw_result)
        except json.JSONDecodeError:
            return {
                "content": raw_result,
            }

    def extract(
        self,
        research_results: list[dict],
    ) -> list[Evidence]:
        evidences = []

        for index, item in enumerate(research_results):
            tool_name = item.get("tool")

            raw_result = item.get("result")

            parsed = self._parse_result(
                raw_result
            )

            if tool_name == "web_search":
                evidences.extend(
                    self._extract_web(
                        parsed,
                        item,
                        index,
                    )
                )
            elif tool_name == "knowledge_search":
                evidences.extend(
                    self._extract_knowledge(
                        parsed,
                        item,
                        index,
                    )
                )
        return evidences

    def _extract_web(
        self,
        data: Any,
        item: dict,
        index: int,
    ) -> list[Evidence]:
        if not isinstance(data, dict):
            return []

        results = data.get("results", [])

        evidences = []

        for result_index, result in enumerate(results):
            content = result.get("content", "")

            if not content:
                continue

            evidence = Evidence(
                evidence_id=(
                    f"E{index + 1}_{result_index + 1}"
                ),
                step_id=item.get("step_id"),
                source_type="web",
                source_title=result.get(
                    "title",
                    "Untitled Web Source",
                ),
                source_url=result.get("url"),
                content=content,
                relevance_score=result.get("score"),
            )

            evidences.append(evidence)

        return evidences

    def _extract_knowledge(
        self,
        data: Any,
        item: dict,
        index: int,
    ) -> list[Evidence]:

        if not isinstance(data, list):
            return []

        evidences = []

        for result_index, result in enumerate(data):

            if not isinstance(result, dict):
                continue

            content = result.get("content", "")

            if not content:
                continue

            metadata = result.get(
                "metadata",
                {},
            )

            evidence = Evidence(
                evidence_id=(
                    f"E{index + 1}_{result_index + 1}"
                ),
                step_id=item.get("step_id"),
                source_type="knowledge",
                source_title=metadata.get(
                    "filename",
                    "Knowledge Base Document",
                ),
                document_id=metadata.get(
                    "document_id"
                ),
                filename=metadata.get(
                    "filename"
                ),
                page=metadata.get("page"),
                content=content,
                relevance_score=result.get("score"),
            )

            evidences.append(evidence)

        return evidences
