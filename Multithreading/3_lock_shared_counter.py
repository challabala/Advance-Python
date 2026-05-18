from __future__ import annotations

import threading


def main() -> None:
    lock = threading.Lock()
    counter = {"value": 0}

    def worker(n: int) -> None:
        for _ in range(n):
            with lock:
                counter["value"] += 1

    threads = [threading.Thread(target=worker, args=(100_000,)) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print("Final counter:", counter["value"])


if __name__ == "__main__":
    main()

