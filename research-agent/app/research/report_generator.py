from langchain_openai import ChatOpenAI

from app.research.schemas import (
    Evidence,
    ResearchReport,
)

import os
from dotenv import load_dotenv
load_dotenv()


class ReportGenerator:
    def __init__(
        self,
        model: str = "qwen-max"
    ):
        self.llm = ChatOpenAI(
            model=model,
            api_key=os.environ["OPENAI_API_KEY"],
            base_url="https://ws-wopagvlf3afu5baf.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
            temperature=0,
        )

        self.structured_llm = (
            self.llm.with_structured_output(ResearchReport)
        )

    def generate(
        self,
        question: str,
        evidences: list[Evidence],
    ) -> ResearchReport:
        if not evidences:
            return ResearchReport(
                title="研究报告",
                executive_summary="没有检索到可用证据，暂时无法形成可靠结论。",
                sections=[],
                conclusion="当前证据不足，无法回答该问题。",
                limitations=[
                    "本次研究没有获得有效证据。"
                ],
            )

        evidence_text = []

        for evidence in evidences:
            evidence_text.append(
                f"""
                Evidence ID: {evidence.evidence_id}
                Source Title: {evidence.source_title}
                Content: {evidence.content}
                """
            )
        prompt = f"""
你是一名严谨的研究分析助手。

请根据用户问题和提供的证据生成研究报告。

用户问题：
{question}

可用证据：
{chr(10).join(evidence_text)}

要求：

1. 只能使用提供的证据。
2. 不得编造事实、数据、来源或证据编号。
3. 每个报告章节都必须填写 evidence_ids。
4. evidence_ids 只能使用输入中真实存在的 Evidence ID。
5. 如果证据不足，必须明确说明。
6. 不同证据存在冲突时，指出冲突，不要擅自选择一个结论。
7. 不要把推测写成已经证实的事实。
8. 输出结构必须符合给定的 Pydantic Schema。
9. 请以 JSON 格式返回结果，顶层 JSON 直接符合给定的 Pydantic Schema，不要添加额外包装字段。
10. 顶层必须包含 title、executive_summary、sections、conclusion 和 limitations 字段。
11. sections 中每项必须包含 title、content 和 evidence_ids，evidence_ids 必须是证据 ID 字符串数组，不要使用逗号拼接的字符串。
12. 即使只有一个证据 ID 或一条限制，也必须使用 JSON 数组，例如 evidence_ids: ["E2_3"]、limitations: ["本报告仅基于现有证据"]。
13. conclusion 是必填字符串，必须直接提供结论文本，不要省略，也不要把它放在其他字段中。

请生成一份结构清晰的研究报告。
"""

        report = self.structured_llm.invoke(
            prompt
        )

        normalized_sections = []
        for section in report.sections:
            evidence_ids = section.evidence_ids
            if isinstance(evidence_ids, str):
                evidence_ids = [
                    item.strip()
                    for item in evidence_ids.split(",")
                    if item.strip()
                ]
            normalized_sections.append(
                section.model_copy(update={"evidence_ids": evidence_ids})
            )

        limitations = report.limitations
        if isinstance(limitations, str):
            limitations = [limitations] if limitations.strip() else []

        report = report.model_copy(
            update={
                "sections": normalized_sections,
                "limitations": limitations,
            }
        )

        return report
