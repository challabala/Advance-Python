# Async (`asyncio`)

This folder contains small examples demonstrating Python async programming.

## Theory (what to know)

- **Concurrency vs parallelism**: `asyncio` is *concurrent* (many tasks make progress) but usually single-threaded; it helps most for **I/O-bound** work.
- **Coroutine**: a function declared with `async def`. Calling it returns a coroutine object; it runs only when awaited/scheduled.
- **`await`**: yields control back to the event loop until the awaited operation completes.
- **Task**: a coroutine scheduled to run concurrently (created via `asyncio.create_task`).
- **Event loop**: scheduler that drives coroutines; handles timers, socket readiness, task switching.

## Real-world use cases

- Calling multiple APIs concurrently (fan-out/fan-in).
- WebSocket clients/servers (streaming).
- High-throughput I/O services (FastAPI/Starlette style).
- Orchestrating many independent I/O operations with timeouts and cancellation.

## Common pitfalls

- **Blocking calls inside async**: `time.sleep()`, CPU-heavy loops, blocking DB drivers will freeze the event loop.
  - Fix: use async libraries or offload with `asyncio.to_thread(...)` / executors.
- **Forgetting to await**: coroutine created but never awaited → no work done.
- **Cancellation**: cancelled tasks raise `asyncio.CancelledError`; always clean up in `finally`.

## Interview questions to practice

- What’s the difference between a coroutine and a task?
- Why does `asyncio` help I/O-bound workloads but not CPU-bound ones?
- How do you add a timeout and handle cancellation correctly?
- When do you prefer threads over `asyncio`?

## Files

- `1_basics.py` — `async def` + `await asyncio.sleep(...)`.
- `2_await_api.py` — awaiting an async "API call".
- `3_gather_concurrency.py` — run multiple coroutines concurrently with `asyncio.gather`.
- `4_tasks_timeout.py` — create tasks, wait with timeout, and handle cancellation.

## Run

```powershell
python .\Async\3_gather_concurrency.py
python .\Async\4_tasks_timeout.py
```
