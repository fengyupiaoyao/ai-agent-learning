import asyncio
import json

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse

from app.tasks.schemas import TaskCreate

router = APIRouter(
    prefix="/api/tasks",
    tags=["tasks"],
)

task_manager = None


def set_task_manager(manager):
    global task_manager
    task_manager = manager


@router.post("")
async def create_task(request: TaskCreate):
    return await task_manager.create_task(request.question)


@router.get("")
async def list_tasks(limit: int = 20):
    return await task_manager.list_tasks(limit)


@router.get("/{task_id}")
async def get_task(task_id: str):
    task = await task_manager.get_task(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    return task


@router.get("/{task_id}/events")
async def task_events(
    task_id: str,
    request: Request,
):
    task = await task_manager.get_task(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found",
        )

    last_id = request.headers.get(
        "last-event-id",
        "0",
    )

    try:
        cursor = max(0, int(last_id))
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid Last-Event-ID",
        )

    async def event_generator():
        nonlocal cursor

        while True:
            if await request.is_disconnected():
                break

            events = await task_manager.list_events(task_id, cursor)

            for item in events:
                cursor = item["id"]

                yield (
                    f"id: {item['id']}\n"
                    f"event: {item['event_type']}\n"
                    f"data: {json.dumps(item['payload'], ensure_ascii=False)}\n\n"
                )

            current = await task_manager.get_task(task_id)

            if current and current["status"] in {
                "succeeded",
                "failed",
                "cancelled",
            }:
                break

            await asyncio.sleep(0.5)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )
