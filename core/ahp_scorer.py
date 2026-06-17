import skcriteria as skc
from skcriteria.madm import simple
from skcriteria.preprocessing import invert_objectives, scalers 
from typing import List, Tuple
from models.schemas import Task

def calculate_priorities(tasks: List[Task], weights: List[float]) -> List[Tuple[str, float]]:
    """
    Оценивает задачи с использованием scikit-criteria.
    Возвращает список кортежей (task_id, итоговый вес/приоритет).
    """
    if not tasks:
        return []

    # Извлекаем данные из Pydantic-моделей
    task_ids = [t.task_id for t in tasks]
    matrix = [
        [t.urgency, t.complexity, t.value] for t in tasks
    ]

    # Направления оптимизации:
    # Срочность -> max, Сложность -> min (чем проще, тем выше приоритет), Ценность -> max
    objectives = [max, min, max]

    # Создаем матрицу решений
    dm = skc.mkdm(
        matrix,
        objectives,
        weights=weights,
        alternatives=task_ids,
        criteria=["urgency", "complexity", "value"]
    )

    # Используем напрямую импортированные классы
    inverter = invert_objectives.InvertMinimize()
    dm_inv = inverter.transform(dm)

    scaler = scalers.SumScaler(target="matrix")
    dm_norm = scaler.transform(dm_inv)

    # Применяем модель взвешенной суммы
    decider = simple.WeightedSumModel()
    decision = decider.evaluate(dm_norm)

    # Извлекаем итоговые оценки (scores)
    scores = decision.e_.score
    
    result = list(zip(task_ids, [float(s) for s in scores]))
    result.sort(key=lambda x: x[1], reverse=True)
    
    return result