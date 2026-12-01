import asyncio
import uuid

from datetime import datetime, timezone
from typing import Any, Callable

from app.tasks.repository import TaskRepository


def now_iso():
    return datetime.now(timezone.utc).isoformat()


class TaskManager:
    def __init__(
        self,
        repository: TaskRepository,
        research_service,
    ):
        self.repository = repository
        self.research_service = research_service
        self.running_tasks: dict[str, asyncio.Task] = {}

    async def db(
        self,
        func,
        *args,
        **kwargs
    ):
        return await asyncio.to_thread(
            lambda: func(*args, **kwargs)
        )

    async def emit(
        self,
        task_id: str,
        event_type: str,
        payload: dict[str, Any],
    ):
        timestamp = now_iso()

        await self.db(
            self.repository.add_event,
            task_id,
            event_type,
            payload,
            timestamp,
        )

    async def report_progress(
        self,
        task_id: str,
        step: str,
        progress: int,
        message: str,
    ):
        await self.db(
            self.repository.update_task,
            task_id,
            progress=progress,
            current_step=step,
            updated_at=now_iso(),
        )

        await self.emit(
            task_id,
            "progress",
            {
                "status": "running",
                "progress": progress,
                "step": step,
                "message": message,
            },
        )

    async def create_task(self, question: str):
        task_id = str(uuid.uuid4())
        timestamp = now_iso()

        await self.db(
            self.repository.create_task,
            {
                "id": task_id,
                "question": question,
                "created_at": timestamp,
            }
        )

        await self.emit(
            task_id,
            "task_created",
            {
                "status": "pending",
                "progress": 0,
                "message": "任务已创建",
            }
        )

        job = asyncio.create_task(
            self.execute_task(task_id, question)
        )

        self.running_tasks[task_id] = job

        return await self.get_task(task_id)

    async def execute_task(
        self,
        task_id: str,
        question: str,
    ):
        try:
            await self.db(
                self.repository.update_task,
                task_id,
                status="running",
                updated_at=now_iso(),
            )

            await self.emit(
                task_id,
                "task_started",
                {
                    "status": "running",
                    "progress": 0,
                    "message": "Agent 开始执行",
                }
            )

            async def on_progress(
                step: str,
                progress: int,
                message: str,
            ):
                await self.report_progress(
                    task_id,
                    step,
                    progress,
                    message,
                )

            result = await self.research_service.research_with_progress(
                question=question,
                on_progress=on_progress,
            )

            finished_at = now_iso()

            await self.db(
                self.repository.update_task,
                task_id,
                status="succeeded",
                progress=100,
                current_step="completed",
                result=result,
                updated_at=finished_at,
                finished_at=finished_at,
            )

            await self.emit(
                task_id,
                "task_completed",
                {
                    "status": "succeeded",
                    "progress": 100,
                    "message": "研究任务完成",
                }
            )

        except asyncio.CancelledError:
            finished_at = now_iso()

            await self.db(
                self.repository.update_task,
                task_id,
                status="cancelled",
                updated_at=finished_at,
                finished_at=finished_at,
            )

            raise

        except Exception as exc:
            finished_at = now_iso()

            await self.db(
                self.repository.update_task,
                task_id,
                status="failed",
                error=str(exc),
                updated_at=finished_at,
                finished_at=finished_at,
            )

            await self.emit(
                task_id,
                "task_failed",
                {
                    "status": "failed",
                    "message": "研究任务执行失败",
                    "error": str(exc),
                }
            )

        finally:
            self.running_tasks.pop(task_id, None)

    async def get_task(self, task_id: str):
        return await self.db(
            self.repository.get_task,
            task_id,
        )

    async def list_tasks(self, limit: int = 20):
        return await self.db(
            self.repository.list_tasks,
            limit,
        )

    async def list_events(self, task_id: str, after_id: int = 0):
        return await self.db(
            self.repository.list_events,
            task_id,
            after_id,
        )
