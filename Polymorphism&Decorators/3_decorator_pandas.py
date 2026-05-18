import pandas as pd

# 1. Define the custom pandas decorator
def pandas_parquet_saver(fx):
    def main_function(*args, **kwargs):
        # Execute the original function to get the DataFrame
        response = fx(*args, **kwargs)
        
        # Output destination file name
        target_file = "temporary.parquet"
        
        # Intercept the returned DataFrame and automatically save it to Parquet
        try:
            response.to_parquet(target_file)
            print(f"[Decorator Log]: Automatically converted and saved data to {target_file}")
        except ImportError:
            print("[Decorator Log]: Missing parquet engine. Install: python -m pip install pyarrow")
        
        return response
    return main_function

# 2. Apply the decorator to the static data function
@pandas_parquet_saver
def get_static_orders_data():
    print("Executing core logic: Generating static dataset...")
    
    # Simulating data retrieval by defining a static dictionary
    static_data = {
        "order_id": [1001, 1002, 1003, 1004],
        "product": ["Laptop", "Mouse", "Monitor", "Keyboard"],
        "amount": [1200, 25, 300, 45],
        "status": ["Completed", "Pending", "Completed", "Shipped"]
    }
    
    # Return directly as a pandas DataFrame
    return pd.DataFrame(static_data)

# 3. Test execution 
orders_df = get_static_orders_data()

# Display the resulting DataFrame structure
print("\nResulting DataFrame:")
print(orders_df)
