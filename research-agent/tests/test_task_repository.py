from app.tasks.repository import TaskRepository


def test_create_and_get_task(tmp_path):
    db_path = str(tmp_path / "test.db")

    repo = TaskRepository(db_path)

    task = {
        "id": "test-001",
        "question": "测试研究任务",
        "created_at": "2026-12-01T10:00:00+00:00",
    }

    repo.create_task(task)

    result = repo.get_task("test-001")

    assert result is not None
    assert result["id"] == "test-001"
    assert result["status"] == "pending"


def test_add_and_list_events(tmp_path):
    repo = TaskRepository(
        str(tmp_path / "test.db")
    )

    repo.create_task({
        "id": "test-002",
        "question": "测试事件",
        "created_at": "2026-12-01T10:00:00+00:00",
    })

    repo.add_event(
        "test-002",
        "progress",
        {
            "progress": 50,
            "message": "测试进度",
        },
        "2026-12-01T10:00:01+00:00",
    )

    events = repo.list_events("test-002")

    assert len(events) == 1
    assert events[0]["event_type"] == "progress"
    assert events[0]["payload"]["progress"] == 50


def test_event_cursor(tmp_path):
    repo = TaskRepository(
        str(tmp_path / "test.db")
    )

    repo.create_task({
        "id": "test-003",
        "question": "测试游标",
        "created_at": "2026-12-01T10:00:00+00:00",
    })

    first_id = repo.add_event(
        "test-003", "progress", {"progress": 10}, "t1"
    )

    repo.add_event(
        "test-003", "progress", {"progress": 20}, "t2"
    )

    events = repo.list_events(
        "test-003",
        after_id=first_id,
    )

    assert len(events) == 1
    assert events[0]["payload"]["progress"] == 20
