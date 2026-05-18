import asyncio
import random


async def fetch_order(order_id: int) -> dict:
    delay_s = random.uniform(0.2, 1.0)
    await asyncio.sleep(delay_s)
    return {"order_id": order_id, "delay_s": round(delay_s, 3)}


async def main() -> None:
    order_ids = [1001, 1002, 1003, 1004, 1005]
    results = await asyncio.gather(*(fetch_order(oid) for oid in order_ids))
    print("Fetched:", results)


if __name__ == "__main__":
    asyncio.run(main())

