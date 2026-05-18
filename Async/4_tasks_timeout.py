import asyncio


async def slow_operation() -> str:
    await asyncio.sleep(2)
    return "done"


async def main() -> None:
    task = asyncio.create_task(slow_operation())
    try:
        result = await asyncio.wait_for(task, timeout=0.5)
        print("Result:", result)
    except asyncio.TimeoutError:
        print("Timed out; cancelling task...")
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            print("Task cancelled.")


if __name__ == "__main__":
    asyncio.run(main())

