
import asyncio
import time


async def worker(
    task_id: int,
    semaphore: asyncio.Semaphore
):
    async with semaphore:
        print(f"Starting task {task_id}")
        await asyncio.sleep(1)
        print(f"Finished task {task_id}")


async def main():
    semaphore = asyncio.Semaphore(5)

    start = time.perf_counter()

    await asyncio.gather(
        *(worker(i, semaphore) for i in range(1, 11))
    )

    elapsed = time.perf_counter() - start
    print(f"\nTotal time: {elapsed:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())
