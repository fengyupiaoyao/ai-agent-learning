import pytest


@pytest.fixture
def sample_question():
    return "什么是 LangGraph？"


@pytest.fixture
def sample_evidence():
    return [
        {
            "source_id": "doc_001",
            "content": (
                "LangGraph is a framework "
                "for building stateful agents."
            ),
        },
        {
            "source_id": "doc_002",
            "content": (
                "LangGraph supports StateGraph "
                "and conditional routing."
            ),
        },
    ]


@pytest.fixture
def sample_citations():
    return [
        {
            "source_id": "doc_001",
            "quote": "building stateful agents",
        }
    ]
