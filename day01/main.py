
import json
import requests
from datetime import datetime, timezone
import logging

logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)

def fetch_tasks(limit: int = 10) -> list:
    url = "https://jsonplaceholder.typicode.com/todos"
    # url = "https://jsonplaceholder.typicode.com/invalid-endpoint-for-testing"
    response = requests.get(
        url,
        params={"_limit": limit},
        timeout=15
    )

    response.raise_for_status()
    logger.info(
        "API request successful. Status code: %s",
        response.status_code
    )
    return response.json()


def filter_completed(tasks: list) -> list:
    return [
        task for task in tasks
        if task["completed"] is True
    ]

def calculate_statistics(tasks: list) -> dict:
    total = len(tasks)

    completed = [
        task for task in tasks
        if task["completed"] is True
    ]

    completed_count = len(completed)

    completion_rate = (
        completed_count / total * 100
        if total > 0 else 0
    )

    return {
        "total_tasks": total,
        "completed_tasks": completed_count,
        "completion_rate": round(completion_rate, 2),
        "highest_task_id": max(
            (task["id"] for task in tasks),
            default=None
        )
    }

def main():
    try:
        user_input = input("How many tasks would you like to retrieve? ")

        try:
            limit = int(user_input)
        except ValueError:
            print("Please enter a valid integer.")
            return

        if not 1 <= limit <= 200:
            print("Please enter a number between 1 and 200.")
            return

        tasks = fetch_tasks(limit)

        completed_tasks = filter_completed(tasks)

        statistics = calculate_statistics(tasks)

        print("\n=== Task Statistics ===")
        print(f"Total tasks: {statistics['total_tasks']}")
        print(f"Completed: {statistics['completed_tasks']}")
        print(f"Completion rate: {statistics['completion_rate']}%")
        print(f"Highest task ID: {statistics['highest_task_id']}")

        report = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "statistics": statistics,
            "completed_tasks": completed_tasks
        }

        with open("completed_tasks.json", "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print(f"Total tasks: {len(tasks)}")
        print(f"Completed tasks: {len(completed_tasks)}")
        print("Successfully saved completed_tasks.json")

        logger.info(
            "Processed %s tasks successfully",
            len(tasks)
        )

    except requests.RequestException as error:
        logger.exception("API request failed")
        print(f"API error: {error}")

    except (ValueError, KeyError, TypeError) as error:
        logger.exception("Data processing failed")
        print(f"Data processing error: {error}")


if __name__ == "__main__":
    main()
