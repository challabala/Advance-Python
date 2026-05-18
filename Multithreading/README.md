# Multithreading

Threading examples: creating threads, sharing state safely, and using thread pools.

## Theory (what to know)

- **Threads** run in the same process and share memory.
- Python has the **GIL (Global Interpreter Lock)** in CPython: only one thread executes Python bytecode at a time.
  - Threads still help a lot for **I/O-bound** work (network, disk) because the GIL is released during many blocking I/O operations.
  - For **CPU-bound** work, prefer **multiprocessing** or native extensions (NumPy, etc.).

### Thread safety

- Race conditions happen when multiple threads mutate shared state without synchronization.
- Common tools:
  - `threading.Lock` for mutual exclusion.
  - `queue.Queue` for producer/consumer (thread-safe).
  - `concurrent.futures.ThreadPoolExecutor` for structured concurrency + futures.

## Real-world use cases

- Concurrent HTTP requests using blocking libraries.
- Background workers that do I/O (upload/download, file scanning).
- Wrapping blocking SDKs in a thread pool from async apps (`asyncio.to_thread`).

## Common pitfalls

- Deadlocks (locks acquired in inconsistent order).
- Holding locks too long (hurts throughput).
- Sharing complex mutable structures without clear ownership.
- Mistaking threads for CPU scaling in CPython.

## Interview questions to practice

- Explain the GIL and what it means for performance.
- Thread vs process: when would you choose each?
- How do you safely update shared state?
- What does `ThreadPoolExecutor` give you over manual threads?

## Files

- `1_multithread.py` — basic threads.
- `2_threadpool_requests.py` — `ThreadPoolExecutor` + collect results.
- `3_lock_shared_counter.py` — protect shared state with a `Lock`.

## Run

```powershell
python .\Multithreading\2_threadpool_requests.py
python .\Multithreading\3_lock_shared_counter.py
```
