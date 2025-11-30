from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
import uuid

app = FastAPI(
    title="Chemira Cloud Task Manager API",
    description="Simple demo API for tasks, used as a containerized app on ECS Fargate.",
    version="1.0.0",
)


class Task(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False


# In-memory store for demo purposes
TASKS: Dict[str, Task] = {}


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}


@app.get("/tasks", tags=["tasks"])
def list_tasks():
    return [{"id": task_id, **task.dict()} for task_id, task in TASKS.items()]


@app.post("/tasks", tags=["tasks"])
def create_task(task: Task):
    task_id = str(uuid.uuid4())
    TASKS[task_id] = task
    return {"id": task_id, **task.dict()}


@app.get("/tasks/{task_id}", tags=["tasks"])
def get_task(task_id: str):
    if task_id not in TASKS:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, **TASKS[task_id].dict()}


@app.put("/tasks/{task_id}", tags=["tasks"])
def update_task(task_id: str, updated: Task):
    if task_id not in TASKS:
        raise HTTPException(status_code=404, detail="Task not found")
    TASKS[task_id] = updated
    return {"id": task_id, **updated.dict()}


@app.delete("/tasks/{task_id}", tags=["tasks"])
def delete_task(task_id: str):
    if task_id not in TASKS:
        raise HTTPException(status_code=404, detail="Task not found")
    del TASKS[task_id]
    return {"status": "deleted"}
