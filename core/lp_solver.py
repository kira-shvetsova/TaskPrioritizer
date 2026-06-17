import pulp
from typing import List, Dict, Tuple
from models.schemas import Task, Developer

def distribute_tasks(
    tasks: List[Task],
    developers: List[Developer],
    priorities: Dict[str, float]
) -> Tuple[Dict[str, str], str]:
    """
    Распределяет задачи между разработчиками с помощью линейного программирования (PuLP).
    Цель: максимизировать суммарный приоритет взятых в работу задач.
    """
    # Инициализация задачи максимизации
    prob = pulp.LpProblem("Task_Distribution", pulp.LpMaximize)

    # Переменные решения: x[i, j] = 1, если задача i назначена разработчику j
    x = {}
    for t in tasks:
        for d in developers:
            x[(t.task_id, d.dev_id)] = pulp.LpVariable(
                f"x_{t.task_id}_{d.dev_id}", cat=pulp.LpBinary
            )

    # Целевая функция: максимизация суммы приоритетов назначенных задач
    prob += pulp.lpSum(
        priorities.get(t.task_id, 0) * x[(t.task_id, d.dev_id)]
        for t in tasks for d in developers
    )

    # Ограничение 1: Каждая задача может быть назначена не более одного раза
    for t in tasks:
        prob += pulp.lpSum(x[(t.task_id, d.dev_id)] for d in developers) <= 1

    # Ограничение 2: Суммарное время задач не должно превышать доступные часы разработчика
    for d in developers:
        prob += pulp.lpSum(
            t.estimated_hours * x[(t.task_id, d.dev_id)] for t in tasks
        ) <= d.available_hours

    # Запускаем солвер 
    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    # Сбор результатов распределения
    distribution = {}
    status = pulp.LpStatus[prob.status]
    
    if status == "Optimal":
        for t in tasks:
            for d in developers:
                # Если переменная равна 1, задача назначена этому разработчику
                if pulp.value(x[(t.task_id, d.dev_id)]) == 1:
                    distribution[t.task_id] = d.dev_id

    return distribution, status