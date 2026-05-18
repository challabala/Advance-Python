from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import time


def simulate_io(job_id: int) -> str:
    time.sleep(0.3)
    return f"job-{job_id}: ok"


def main() -> None:
    jobs = list(range(1, 9))
    results: list[str] = []

    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(simulate_io, job_id) for job_id in jobs]
        for fut in as_completed(futures):
            results.append(fut.result())

    print("Results:", results)


if __name__ == "__main__":
    main()

