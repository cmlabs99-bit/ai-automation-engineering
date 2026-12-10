
from dataclasses import dataclass


@dataclass
class TaskStatistics:
    total_tasks: int
    completed_tasks: int
    completion_rate: float
    highest_task_id: int | None


class TaskAnalyzer:

    @staticmethod
    def filter_completed(tasks: list[dict]) -> list[dict]:
        return [
            task for task in tasks
            if task["completed"] is True
        ]

    @staticmethod
    def calculate_statistics(tasks: list[dict]) -> TaskStatistics:
        total = len(tasks)

        completed = TaskAnalyzer.filter_completed(tasks)
        completed_count = len(completed)

        rate = round(
            completed_count / total * 100, 2
        ) if total else 0.0

        highest_id = max(
            (task["id"] for task in tasks),
            default=None
        )

        return TaskStatistics(
            total_tasks=total,
            completed_tasks=completed_count,
            completion_rate=rate,
            highest_task_id=highest_id
        )
