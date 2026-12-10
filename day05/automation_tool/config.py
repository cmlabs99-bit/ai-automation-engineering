
from dataclasses import dataclass


@dataclass
class AutomationConfig:
    base_url: str = "https://jsonplaceholder.typicode.com/todos"
    max_concurrent: int = 3
    max_attempts: int = 3
    timeout: float = 10.0

    def validate(self):
        if not self.base_url.startswith(("http://", "https://")):
            raise ValueError("Invalid API URL")

        if self.max_concurrent < 1:
            raise ValueError("Concurrency must be positive")

        if self.max_attempts < 1:
            raise ValueError("Retry attempts must be positive")

        if self.timeout <= 0:
            raise ValueError("Timeout must be positive")
