from itertools import count
from fastapi import FastAPI, HTTPException, status
from app.schemas import TaskCreate, TaskResponse

app = FastAPI(
    title="Project Manager API",
    description="Backend REST API — Week 1 modular foundation",
    version="1.0.0",
)

# Almacenamiento temporal en memoria (se reemplazará por PostgreSQL en Semana 2)
tasks_db: list[TaskResponse] = []
id_counter = count(1)


@app.get("/tasks", response_model=list[TaskResponse])
def list_tasks():
    return tasks_db


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    for task in tasks_db:
        if task.id == task_id:
            return task
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} not found",
    )


@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    new_task = TaskResponse(id=next(id_counter), **task_data.model_dump())
    tasks_db.append(new_task)
    return new_task


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskCreate):
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            updated_task = TaskResponse(id=task_id, **task_data.model_dump())
            tasks_db[index] = updated_task
            return updated_task
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} not found",
    )


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(index)
            return
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} not found",
    )