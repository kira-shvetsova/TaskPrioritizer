from pydantic import BaseModel, Field

class Task(BaseModel):
    """Модель задачи для приоритизации и распределения."""
    task_id: str
    name: str
    # Критерии для метода анализа иерархий (АИИ)
    urgency: int = Field(..., ge=1, le=10, description="Срочность задачи (1-10)")
    complexity: int = Field(..., ge=1, le=10, description="Сложность задачи (1-10)")
    value: int = Field(..., ge=1, le=10, description="Ценность для бизнеса (1-10)")
    # Данные для линейного программирования (ЛП)
    estimated_hours: float = Field(..., gt=0, description="Оценка времени на выполнение (в часах)")

class Developer(BaseModel):
    """Модель исполнителя для балансировки нагрузки."""
    dev_id: str
    name: str
    available_hours: float = Field(..., ge=0, description="Доступное рабочее время (в часах)")