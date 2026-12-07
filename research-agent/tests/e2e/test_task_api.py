from fastapi.testclient import TestClient


def test_create_task(client: TestClient):

    response = client.post(
        "/api/tasks",
        json={
            "question": "什么是 LangGraph？"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "id" in data
    assert data["status"] in {
        "pending",
        "running",
    }


def test_get_nonexistent_task(client: TestClient):

    response = client.get(
        "/api/tasks/not-exists"
    )

    assert response.status_code == 404
