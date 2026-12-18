import json
from dataclasses import asdict
from pathlib import Path

from .workflow import WorkflowResult


def save_workflow_report(
    results: list[WorkflowResult],
    output_path: str,
) -> None:
    path = Path(output_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    report = {
        "total": len(results),
        "completed": sum(
            result.status == "completed"
            for result in results
        ),
        "failed": sum(
            result.status == "failed"
            for result in results
        ),
        "results": [
            asdict(result)
            for result in results
        ],
    }

    with path.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print(f"Report saved to: {path}")
