from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100, examples=["Configurar PostgreSQL"])
    description: str | None = Field(default=None, max_length=300)
    completed: bool = False


class TaskResponse(TaskCreate):
    id: int