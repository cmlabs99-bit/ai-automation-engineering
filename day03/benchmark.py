
import asyncio
import time

import httpx

from async_client import fetch_task


TASK_IDS = list(range(1, 11))


async def fetch_sequentially(client):
    results = []

    for task_id in TASK_IDS:
        task = await fetch_task(client, task_id)
        results.append(task)

    return results


async def fetch_concurrently(client):
    return await asyncio.gather(
        *(fetch_task(client, task_id) for task_id in TASK_IDS)
    )


async def benchmark(name, operation, client):
    start = time.perf_counter()

    results = await operation(client)

    elapsed = time.perf_counter() - start

    print(f"{name}: {elapsed:.3f} seconds")
    return elapsed, results


async def main():
    async with httpx.AsyncClient(timeout=15.0) as client:
        sequential_time, sequential_results = await benchmark(
            "Sequential",
            fetch_sequentially,
            client
        )

        concurrent_time, concurrent_results = await benchmark(
            "Concurrent",
            fetch_concurrently,
            client
        )

    assert [task["id"] for task in sequential_results] == TASK_IDS
    assert [task["id"] for task in concurrent_results] == TASK_IDS

    print("\n=== Performance Comparison ===")
    print(f"Sequential: {sequential_time:.3f}s")
    print(f"Concurrent: {concurrent_time:.3f}s")

    if concurrent_time > 0:
        speedup = sequential_time / concurrent_time
        print(f"Speedup: {speedup:.2f}x")


if __name__ == "__main__":
    asyncio.run(main())
