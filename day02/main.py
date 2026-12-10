
import logging
import requests

from app.client import TaskClient
from app.analyzer import TaskAnalyzer
from app.reporter import TaskReporter


logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    try:
        user_input = input(
            "How many tasks would you like to retrieve? "
        )

        try:
            limit = int(user_input)
        except ValueError:
            print("Please enter a valid integer.")
            return

        client = TaskClient()
        tasks = client.fetch_tasks(limit)

        analyzer = TaskAnalyzer()

        completed = analyzer.filter_completed(tasks)
        statistics = analyzer.calculate_statistics(tasks)

        reporter = TaskReporter()
        reporter.save_report(statistics, completed)

        logger.info("Processed %s tasks", len(tasks))

        print("\n=== Task Statistics ===")
        print(f"Total tasks: {statistics.total_tasks}")
        print(f"Completed: {statistics.completed_tasks}")
        print(f"Completion rate: {statistics.completion_rate}%")
        print(f"Highest task ID: {statistics.highest_task_id}")
        print("Report saved successfully")

    except (requests.RequestException, ValueError, KeyError, TypeError) as error:
        logger.exception("Task automation failed")
        print(f"Application error: {error}")


if __name__ == "__main__":
    main()
