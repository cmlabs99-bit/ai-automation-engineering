
import asyncio
import logging

import httpx

from reliable_client import ReliableAPIClient


BASE_URL = "https://jsonplaceholder.typicode.com/todos"


async def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s"
    )

    timeout = httpx.Timeout(
        connect=5.0,
        read=10.0,
        write=5.0,
        pool=5.0
    )

    urls = [
        f"{BASE_URL}/{task_id}"
        for task_id in range(1, 11)
    ]

    async with httpx.AsyncClient(timeout=timeout) as client:
        api = ReliableAPIClient(
            client,
            max_concurrent=3,
            max_attempts=3
        )

        try:
            results = await asyncio.wait_for(
                api.fetch_many(urls),
                timeout=30.0
            )

        except TimeoutError:
            print("Overall operation timed out")
            return

    successful = 0
    failed = 0

    for url, result in zip(urls, results):
        if isinstance(result, BaseException):
            failed += 1
            print(f"FAILED {url}: {result}")
        else:
            successful += 1
            print(f"SUCCESS Task {result['id']}")

    print("\n=== Summary ===")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")


if __name__ == "__main__":
    asyncio.run(main())
