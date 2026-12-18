import json
from pathlib import Path

from .models import MessageAnalysis


def save_analysis(
    analysis: MessageAnalysis,
    output_path: str,
) -> None:
    path = Path(output_path)

    # Create the output directory if necessary.
    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Save the validated AI analysis as JSON.
    with path.open("w", encoding="utf-8") as file:
        json.dump(
            analysis.model_dump(),
            file,
            indent=2,
            ensure_ascii=False,
        )

    print(f"\nReport saved to: {path}")
