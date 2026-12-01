from fastapi import FastAPI

from app.tasks.repository import TaskRepository
from app.tasks.manager import TaskManager
from app.tasks.routes import router, set_task_manager

from app.agents.research_graph import ResearchGraph
from app.services.knowledge_base_service import KnowledgeBaseService
from app.services.research_service2 import ResearchService2

app = FastAPI(
    title="Research Agent"
)


@app.on_event("startup")
async def startup():
    repository = TaskRepository(
        "data/tasks.db"
    )

    graph = ResearchGraph(
        knowledge_base_service=KnowledgeBaseService(),
        user_id="system",
    )

    research_service = ResearchService2(
        research_graph=graph,
    )

    manager = TaskManager(
        repository,
        research_service
    )

    set_task_manager(manager)

app.include_router(router)
