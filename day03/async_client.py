
import asyncio
import time

import httpx


BASE_URL = "https://jsonplaceholder.typicode.com/todos"


async def fetch_task(
    client: httpx.AsyncClient,
    task_id: int
) -> dict:
    response = await client.get(
        f"{BASE_URL}/{task_id}"
    )

    response.raise_for_status()
    return response.json()


async def fetch_tasks_concurrently(
    task_ids: list[int]
) -> list[dict]:
    async with httpx.AsyncClient(timeout=15.0) as client:
        return await asyncio.gather(
            *(fetch_task(client, task_id) for task_id in task_ids)
        )


async def main():
    task_ids = [1, 2, 3, 4, 5]

    start = time.perf_counter()

    try:
        results = await fetch_tasks_concurrently(task_ids)

        for task in results:
            print(
                f"Task {task['id']}: "
                f"completed={task['completed']}"
            )

        elapsed = time.perf_counter() - start

        print(f"\nRetrieved {len(results)} tasks")
        print(f"Elapsed time: {elapsed:.2f} seconds")

    except (httpx.HTTPError, ValueError, KeyError) as error:
        print(f"Request failed: {error}")


if __name__ == "__main__":
    asyncio.run(main())
