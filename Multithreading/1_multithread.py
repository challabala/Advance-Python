# import time

# def fetch_data(url:str):
#     print(f"Data is fetching from the {url}")
#     time.sleep(3)
#     print(f"Data is fetched from the {url}")
#     return "Data from" + url

# urls = ["http://data/data1","http://data/data2","http://data/data3","http://data/data4"]


# for i in urls:
#     print(fetch_data(i))





import time
from concurrent.futures import ThreadPoolExecutor

# A simulated I/O-bound function (e.g., an API call or file download)
def fetch_api_data(url):
    print(f"[Thread Start]: Fetching from {url}...")
    time.sleep(3)  # Simulates waiting 3 seconds for a server response
    print(f"[Thread Done]: Retrieved data from {url}")
    return f"Data from {url}"

# List of target endpoints to hit
urls_to_fetch = [
    "https://api.example.com/orders",
    "https://api.example.com/products",
    "https://api.example.com/customers",
    "https://api.example.com/metrics"
]

start_time = time.time()

# Using Context Manager ('with') ensures threads clean up properly after exiting
with ThreadPoolExecutor(max_workers=4) as executor:
    # executor.map automatically assigns each item in the list to a worker thread
    results = executor.map(fetch_api_data, urls_to_fetch)

print("\n--- Execution Summary ---")
print(f"All downloads finished in: {time.time() - start_time:.2f} seconds")
print(f"Collected Results: {list(results)}")
