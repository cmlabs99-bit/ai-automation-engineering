
import json
from pathlib import Path


def save_json_report(
    result: dict,
    output_file: str,
) -> None:
    path = Path(output_file)

    # Create the parent directory if necessary.
    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Save structured results as formatted JSON.
    with path.open("w", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print(f"Report saved to: {path}")
