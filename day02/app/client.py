
import requests


class TaskClient:
    BASE_URL = "https://jsonplaceholder.typicode.com/todos"

    def __init__(self, timeout: int = 15):
        self.timeout = timeout

    def fetch_tasks(self, limit: int = 10) -> list[dict]:
        if not 1 <= limit <= 200:
            raise ValueError("Limit must be between 1 and 200")

        response = requests.get(
            self.BASE_URL,
            params={"_limit": limit},
            timeout=self.timeout
        )

        response.raise_for_status()
        data = response.json()

        if not isinstance(data, list):
            raise ValueError("Expected a list of tasks")

        return data
