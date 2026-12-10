
import argparse
import asyncio

from .config import AutomationConfig
from .runner import run_automation
from .reporter import save_json_report


def main():
    parser = argparse.ArgumentParser(
        description="Day 5 Python Automation CLI"
    )

    parser.add_argument(
        "--ids",
        nargs="+",
        type=int,
        required=True,
        help="Task IDs to fetch",
    )

    parser.add_argument(
        "--concurrency",
        type=int,
        default=3,
        help="Maximum concurrent HTTP requests",
    )

    parser.add_argument(
        "--retries",
        type=int,
        default=3,
        help="Maximum attempts per request",
    )

    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Save results to a JSON file",
    )

    args = parser.parse_args()

    config = AutomationConfig(
        max_concurrent=args.concurrency,
        max_attempts=args.retries,
    )

    try:
        result = asyncio.run(
            run_automation(config, args.ids)
        )
    except ValueError as error:
        parser.error(str(error))

    print("\n=== Automation Summary ===")
    print(f"Total: {result['total']}")
    print(f"Successful: {result['success_count']}")
    print(f"Failed: {result['failure_count']}")

    for item in result["successful"]:
        print(f"SUCCESS Task {item['task_id']}")

    for item in result["failed"]:
        print(
            f"FAILED Task {item['task_id']}: "
            f"{item['error']}"
        )

    if args.output:
        try:
            save_json_report(result, args.output)
        except OSError as error:
            parser.exit(
                status=1,
                message=f"Could not save report: {error}\n",
            )

    if result["failure_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
