
import asyncio
import sys
from pathlib import Path

import httpx

from .config import AutomationConfig


# Reuse our existing Day 4 HTTP client.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY04_DIR = PROJECT_ROOT / "day04"

if str(DAY04_DIR) not in sys.path:
    sys.path.insert(0, str(DAY04_DIR))

from reliable_client import ReliableAPIClient


async def run_automation(
    config: AutomationConfig,
    task_ids: list[int],
) -> dict:
    config.validate()

    if not task_ids or any(task_id < 1 for task_id in task_ids):
        raise ValueError("Provide positive task IDs")

    urls = [
        f"{config.base_url.rstrip('/')}/{task_id}"
        for task_id in task_ids
    ]

    async with httpx.AsyncClient(
        timeout=httpx.Timeout(config.timeout)
    ) as client:
        api = ReliableAPIClient(
            client,
            max_concurrent=config.max_concurrent,
            max_attempts=config.max_attempts,
        )

        results = await api.fetch_many(urls)

    successful = []
    failed = []

    for task_id, url, result in zip(task_ids, urls, results):
        if isinstance(result, BaseException):
            failed.append({
                "task_id": task_id,
                "url": url,
                "error": str(result),
            })
        else:
            successful.append({
                "task_id": task_id,
                "data": result,
            })

    return {
        "total": len(task_ids),
        "successful": successful,
        "failed": failed,
        "success_count": len(successful),
        "failure_count": len(failed),
    }
