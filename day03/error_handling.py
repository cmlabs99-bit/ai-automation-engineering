import asyncio

import httpx

from async_client import fetch_task


async def main():
    task_ids = [1, 2, 999999, 4]

    async with httpx.AsyncClient(timeout=15.0) as client:
        results = await asyncio.gather(
            *(fetch_task(client, task_id) for task_id in task_ids),
            return_exceptions=True
        )

    successful = []
    failed = []

    for task_id, result in zip(task_ids, results):
        if isinstance(result, BaseException):
            failed.append(task_id)
            print(f"Task {task_id}: ERROR - {result}")
        elif not result or "id" not in result:
            failed.append(task_id)
            print(f"Task {task_id}: ERROR - Invalid response")
        else:
            successful.append(result)
            print(f"Task {task_id}: SUCCESS")

    print("\n=== Summary ===")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(failed)}")


if __name__ == "__main__":
    asyncio.run(main())
