# Polymorphism & Decorators

Polymorphism: one interface, multiple implementations.
Decorators: wrap/extend a function without changing its code.

## Theory (what to know)

### Polymorphism (Python style)

- Python is **duck-typed**: “If it quacks like a duck…”
- Polymorphism often comes from:
  - Different classes implementing the same method names.
  - Protocols / abstract base classes (optional).
  - Functions that accept *any* object with a required interface.

### Decorators

- A decorator is a callable that takes a function and returns a new function.
- Use `functools.wraps` to preserve function metadata (name, docstring).
- Common use cases: logging, timing, caching, retries, access control, validation.

## Real-world use cases

- API rate limiting / retry decorators.
- Tracing and metrics (timing, counters).
- Validation layers around business logic.
- Data pipelines: “transform then persist” wrappers.

## Common pitfalls

- Forgetting `@wraps` (breaks introspection and tooling).
- Decorators that swallow exceptions or change return types unexpectedly.
- Too many decorators → hard-to-debug call stacks.

## Interview questions to practice

- What is a decorator and how does `@decorator` syntax work?
- Why is `functools.wraps` important?
- Give an example where polymorphism is better than `if/elif` chains.

## Files

- `1_polymorphism.py` — basic polymorphism example.
- `2_decorators.py` — simple decorators.
- `3_decorator_pandas.py` — decorator that saves a DataFrame to Parquet.
- `4_timing_decorator.py` — measure function execution time with `functools.wraps`.

## Run

```powershell
python ".\\Polymorphism&Decorators\\4_timing_decorator.py"
```
