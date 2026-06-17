import pytest
from models.schemas import Task
from core.ahp_scorer import calculate_priorities

def test_calculate_priorities_empty():
    """Если список задач пуст, функция должна вернуть пустой список и не упасть с ошибкой."""
    assert calculate_priorities([], [0.4, 0.2, 0.4]) == []

def test_calculate_priorities_logic():
    """Проверка логики: 'идеальная' задача должна получить больший вес, чем 'ужасная'."""
    tasks = [
        # Идеальная задача: супер-срочная, очень простая (сложность = 1), максимальная ценность
        Task(task_id="T1", name="Perfect Task", urgency=10, complexity=1, value=10, estimated_hours=2.0),
        # Ужасная задача: вообще не срочная, очень сложная (сложность = 10), минимальная ценность
        Task(task_id="T2", name="Bad Task", urgency=1, complexity=10, value=1, estimated_hours=2.0)
    ]
    
    # Веса из нашего конфига: Срочность (0.4), Сложность (0.2), Ценность (0.4)
    weights = [0.4, 0.2, 0.4]
    
    result = calculate_priorities(tasks, weights)
    
    # Проверяем, что вернулись обе задачи
    assert len(result) == 2
    
    # Задача T1 должна занять первое место в отсортированном списке
    assert result[0][0] == "T1"
    assert result[1][0] == "T2"
    
    # Итоговый скор (вес) задачи T1 должен быть математически больше, чем у T2
    assert result[0][1] > result[1][1]