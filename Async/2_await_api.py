# import time


# def api_call():
#     time.sleep(3)
#     return "Data Method"

# def execute():
#     print("Executing API call")
#     res = api_call()

#     print("Data Fetched:",res)

# execute()

import asyncio


async def api_call():
    await asyncio.sleep(3)
    return "orders data"


async def execute():
    print("Executing API")
    res = await api_call()
    print("Data fetched", res)
asyncio.run(execute())
