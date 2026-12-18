import argparse
import sys
from pathlib import Path

from .reporter import save_workflow_report
from .workflow import SupportWorkflow


def main():
    parser = argparse.ArgumentParser(
        description="AI Customer Support Workflow"
    )

    parser.add_argument(
        "--message",
        type=str,
        required=True,
        help="Customer message to process",
    )

    parser.add_argument(
        "--output",
        type=str,
        default="reports/workflow.json",
        help="JSON report path",
    )

    args = parser.parse_args()

    # Import Day 6 modules from the sibling directory.
    project_root = Path(__file__).resolve().parents[2]
    day06_path = project_root / "day06"

    if str(day06_path) not in sys.path:
        sys.path.insert(0, str(day06_path))

    from ai_automation.config import AIConfig
    from ai_automation.llm_client import LLMClient
    from ai_automation.analyzer import CustomerMessageAnalyzer
    from dotenv import load_dotenv

    load_dotenv(day06_path / ".env")
    try:
        config = AIConfig.from_env()

        llm = LLMClient(config)

        analyzer = CustomerMessageAnalyzer(llm)

        workflow = SupportWorkflow(analyzer)

        result = workflow.process(args.message)

        print("\n=== AI SUPPORT WORKFLOW ===")
        print("Status:", result.status)

        if result.analysis:
            print("Category:", result.analysis["category"])
            print("Priority:", result.analysis["priority"])
            print("Sentiment:", result.analysis["sentiment"])
            print("Summary:", result.analysis["summary"])

        if result.routing:
            print("Department:", result.routing.department)
            print("Queue:", result.routing.queue)
            print(
                "Escalation:",
                result.routing.requires_escalation,
            )

        if result.error:
            print("Error:", result.error)

        save_workflow_report(
            [result],
            args.output,
        )

        if result.status == "failed":
            raise SystemExit(1)

    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
