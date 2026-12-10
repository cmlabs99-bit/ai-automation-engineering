
from app.analyzer import TaskAnalyzer


def test_filter_completed():
    tasks = [
        {"id": 1, "completed": True},
        {"id": 2, "completed": False},
        {"id": 3, "completed": True}
    ]

    result = TaskAnalyzer.filter_completed(tasks)

    assert len(result) == 2
    assert [task["id"] for task in result] == [1, 3]


def test_calculate_statistics():
    tasks = [
        {"id": 1, "completed": True},
        {"id": 2, "completed": False},
        {"id": 3, "completed": True}
    ]

    stats = TaskAnalyzer.calculate_statistics(tasks)

    assert stats.total_tasks == 3
    assert stats.completed_tasks == 2
    assert stats.completion_rate == 66.67
    assert stats.highest_task_id == 3


def test_empty_tasks():
    stats = TaskAnalyzer.calculate_statistics([])

    assert stats.total_tasks == 0
    assert stats.completed_tasks == 0
    assert stats.completion_rate == 0
    assert stats.highest_task_id is None
