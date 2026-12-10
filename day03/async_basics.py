import asyncio
import time


async def perform_task(name: str, delay: float):
    print(f"Starting {name}")

    await asyncio.sleep(delay)

    print(f"Finished {name}")
    return name


async def main():
    start = time.perf_counter()

    results = await asyncio.gather(
        perform_task("Task A", 2),
        perform_task("Task B", 2),
        perform_task("Task C", 2)
    )

    elapsed = time.perf_counter() - start

    print("Results:", results)
    print(f"Total time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
