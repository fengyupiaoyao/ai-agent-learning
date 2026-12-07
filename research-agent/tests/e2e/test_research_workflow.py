import pytest


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_complete_research_workflow(
    test_task_manager,
):

    task = await test_task_manager.create_task(
        "什么是 LangGraph？"
    )

    task_id = task["id"]

    # 等待后台任务结束
    job = test_task_manager.running_tasks.get(
        task_id
    )

    if job:
        await job

    result = await test_task_manager.get_task(
        task_id
    )

    assert result is not None

    assert result["status"] == "succeeded"

    assert result["progress"] == 100

    assert result["result"] is not None

    events = await test_task_manager.list_events(
        task_id
    )

    event_types = [
        event["event_type"]
        for event in events
    ]

    assert "task_created" in event_types
    assert "task_started" in event_types
    assert "task_completed" in event_types


@pytest.mark.e2e
@pytest.mark.asyncio
async def test_research_failure(
    failing_task_manager,
):

    task = await failing_task_manager.create_task(
        "测试失败处理"
    )

    job = failing_task_manager.running_tasks.get(
        task["id"]
    )

    if job:
        await job

    result = await failing_task_manager.get_task(
        task["id"]
    )

    assert result["status"] == "failed"
    assert result["error"] is not None
