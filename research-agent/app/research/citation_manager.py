from app.research.schemas import (
    Evidence,
    Source,
    ResearchReport,
)


class CitationManager:
    def validate(
        self,
        report: ResearchReport,
        evidences: list[Evidence],
    ) -> None:
        valid_ids = {
            evidence.evidence_id
            for evidence in evidences
        }

        for section in report.sections:
            for evidence_id in section.evidence_ids:

                if evidence_id not in valid_ids:

                    raise ValueError(
                        f"报告引用了不存在的证据: {evidence_id}"
                    )

    def render(
        self,
        report: ResearchReport,
        evidences: list[Evidence],
        sources: list[Source],
    ) -> str:
        # 先校验 Evidence ID
        self.validate(
            report,
            evidences,
        )

        evidence_mapping = {
            evidence.evidence_id: evidence
            for evidence in evidences
        }

        lines = []

        lines.append(
            f"# {report.title}"
        )

        lines.append("")

        lines.append("## 摘要")

        lines.append(
            report.executive_summary
        )

        lines.append("")

        for section in report.sections:

            lines.append(
                f"## {section.title}"
            )

            lines.append(
                section.content
            )

            citation_ids = []

            for evidence_id in section.evidence_ids:

                evidence = evidence_mapping[
                    evidence_id
                ]

                if evidence.citation_id:
                    citation_ids.append(
                        evidence.citation_id
                    )

            # 去掉重复引用，同时保持顺序
            citation_ids = list(
                dict.fromkeys(citation_ids)
            )

            if citation_ids:

                citation_text = " ".join(
                    f"[{citation_id}]"
                    for citation_id in citation_ids
                )

                lines.append(
                    f"引用：{citation_text}"
                )

            lines.append("")

        lines.append("## 结论")

        lines.append(
            report.conclusion
        )

        lines.append("")

        if report.limitations:

            lines.append("## 研究局限")

            for limitation in report.limitations:

                lines.append(
                    f"- {limitation}"
                )

            lines.append("")

        lines.append("## 参考来源")

        for source in sources:

            if source.source_type == "web":

                lines.append(
                    f"[{source.citation_id}] "
                    f"{source.title} - {source.url}"
                )

            else:

                location = source.filename or source.title

                if source.page is not None:
                    location += f"（第 {source.page} 页）"

                lines.append(
                    f"[{source.citation_id}] "
                    f"{location}"
                )

        return "\n".join(lines)
