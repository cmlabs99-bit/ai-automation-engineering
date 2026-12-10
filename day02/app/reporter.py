
import json
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

from app.analyzer import TaskStatistics


class TaskReporter:

    @staticmethod
    def save_report(
        statistics: TaskStatistics,
        completed_tasks: list[dict],
        filename: str = "completed_tasks.json"
    ) -> None:

        report = {
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "statistics": asdict(statistics),
            "completed_tasks": completed_tasks
        }

        output_path = Path(filename)

        with output_path.open(
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(report, file, indent=4)
            file.write("\n")
