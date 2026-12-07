import pytest
from unittest.mock import AsyncMock


@pytest.mark.integration
@pytest.mark.asyncio
async def test_research_service_calls_progress(
    sample_question,
):

    progress_callback = AsyncMock()

    research_service = ResearchService(
        # 按照你的项目现有依赖注入方式传入 Mock
    )

    result = await research_service.research_with_progress(
        question=sample_question,
        on_progress=progress_callback,
    )

    assert result is not None

    assert progress_callback.await_count >= 1
