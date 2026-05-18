from __future__ import annotations

from functools import wraps
import time


def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            print(f"{func.__name__} took {elapsed_ms:.2f} ms")

    return wrapper


@timed
def compute_sum(n: int) -> int:
    return sum(range(n))


if __name__ == "__main__":
    print("Result:", compute_sum(2_000_000))

