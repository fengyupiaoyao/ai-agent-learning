from app.services.research_service2 import ResearchService2

from app.agents.research_graph import ResearchGraph

from app.services.knowledge_base_service import KnowledgeBaseService


def main():
    graph = ResearchGraph(KnowledgeBaseService(), "test_user_001")

    service = ResearchService2(
        research_graph=graph,
    )

    result = service.run(
        question=(
            "什么是 AI Agent？"
            "请分析其核心架构、主要能力和应用场景。"
        ),
        user_id="test_user_001",
        max_steps=5,
    )

    print("\n========== 研究报告 ==========\n")

    print(result.report)

    print("\n========== 证据统计 ==========\n")

    print(
        "Evidence:",
        result.total_evidence,
    )

    print(
        "Sources:",
        result.total_sources,
    )


if __name__ == "__main__":
    main()
