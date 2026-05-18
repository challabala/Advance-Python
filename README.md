# Advance Python (Examples)

This repo is a set of small, runnable examples grouped by topic.

## How to use this repo (interview-friendly)

- Read the `README.md` inside each folder first (theory + real-world notes).
- Run the scripts and then change inputs to see failures/success cases.
- For interviews, focus on: *tradeoffs*, *pitfalls*, and *why you'd use it in production*.

## Folders

- `Async/` — `asyncio` basics (await, tasks, gathering concurrency).
- `Inheritance/` — single/multi/multiple inheritance and MRO.
- `Multithreading/` — threads, locks, and `concurrent.futures`.
- `OOP/` — classes, constructors, encapsulation, and data loading examples.
- `Polymorphism&Decorators/` — polymorphism + function decorators.
- `Pydantic/` — Pydantic v2 models, fields, validation, and serialization.
- `Files/` — sample data files used by some examples.
- `venv/` — local virtual environment (not meant to be committed).

## Run

From the repo root:

```powershell
python .\Pydantic\1_Basics.py
python .\Async\3_gather_concurrency.py
python .\Multithreading\2_threadpool_requests.py
```

## Interview checklist (quick)

- Async: coroutine vs task, cancellation, blocking calls inside async.
- Threads: GIL, IO-bound vs CPU-bound, locks/queues, executor patterns.
- Inheritance: MRO, `super()`, mixins vs composition, avoiding fragile hierarchies.
- OOP: encapsulation, properties, data validation, SOLID basics.
- Pydantic: validation vs parsing, aliases, serialization, schema generation, error messages.
