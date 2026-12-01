import asyncio

from app.research.evidence_aggregator import (
    EvidenceAggregator,
)

from app.research.report_generator import (
    ReportGenerator,
)

from app.research.citation_manager import (
    CitationManager,
)

from app.research.schemas import (
    FinalResearchResult,
)


class ResearchService2:
    def __init__(
        self,
        research_graph,
    ):
        self.research_graph = research_graph

        self.evidence_aggregator = (
            EvidenceAggregator()
        )

        self.report_generator = (
            ReportGenerator()
        )

        self.citation_manager = (
            CitationManager()
        )

    def run(
        self,
        question: str,
        user_id: str,
        max_steps: int = 5,
    ) -> FinalResearchResult:
        research_result = self.research_graph.invoke(
            question=question,
            max_steps=max_steps,
        )

        research_results = research_result.get(
            "research_results",
            [],
        )

        collection = self.evidence_aggregator.aggregate(
            research_results,
        )

        report = self.report_generator.generate(
            question=question,
            evidences=collection.evidences,
        )
        markdown_report = self.citation_manager.render(
            report=report,
            evidences=collection.evidences,
            sources=collection.sources,
        )

        # 5. 返回最终研究结果
        return FinalResearchResult(
            question=question,
            report=markdown_report,
            evidences=collection.evidences,
            sources=collection.sources,
            total_evidence=len(
                collection.evidences
            ),
            total_sources=len(
                collection.sources
            ),
        )

    async def research_with_progress(
        self,
        question: str,
        on_progress=None,
        user_id: str = "system",
    ) -> str:
        async def report(
            step: str,
            progress: int,
            message: str,
        ):
            if on_progress is not None:
                await on_progress(
                    step,
                    progress,
                    message,
                )

        await report(
            "researching",
            10,
            "Agent 开始研究",
        )

        result = await asyncio.to_thread(
            self.run,
            question=question,
            user_id=user_id,
        )

        await report(
            "reporting",
            90,
            "研究报告已生成",
        )

        return result.model_dump_json(
            indent=2,
        )
