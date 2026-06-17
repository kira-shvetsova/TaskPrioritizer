import pytest
from models.schemas import Task, Developer
from core.lp_solver import distribute_tasks

def test_distribute_tasks_optimal():
    """Проверка идеального распределения по доступным часам."""
    tasks = [
        Task(task_id="T1", name="Task 1", urgency=5, complexity=5, value=5, estimated_hours=4.0),
        Task(task_id="T2", name="Task 2", urgency=5, complexity=5, value=5, estimated_hours=5.0)
    ]
    devs = [
        Developer(dev_id="D1", name="Dev 1", available_hours=4.0),
        Developer(dev_id="D2", name="Dev 2", available_hours=5.0)
    ]
    priorities = {"T1": 0.6, "T2": 0.4}
    
    distribution, status = distribute_tasks(tasks, devs, priorities)
    
    assert status == "Optimal"
    # D1 может взять только T1, так как на T2 ему не хватит времени
    assert distribution["T1"] == "D1"
    # D2 забирает оставшуюся задачу T2
    assert distribution["T2"] == "D2"

def test_distribute_tasks_infeasible_hours():
    """Проверка: задача не должна назначаться, если она превышает лимит времени."""
    tasks = [
        Task(task_id="T1", name="Huge Task", urgency=10, complexity=5, value=10, estimated_hours=20.0)
    ]
    devs = [
        Developer(dev_id="D1", name="Dev 1", available_hours=8.0)
    ]
    priorities = {"T1": 1.0}
    
    distribution, status = distribute_tasks(tasks, devs, priorities)
    
    # Задача не влезла ни в один график, словарь должен быть пуст
    assert "T1" not in distribution