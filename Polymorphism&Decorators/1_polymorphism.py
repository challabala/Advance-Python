class api_fetch:
    def fetch(self):
        print("Fetching the data from API....")
        
class database_fetch:
    def fetch(self):
        print("Fetching data from database...")
        
class s3_fetch:
    def fetch(self):
        print("Fetching data from s3...")

# Creating instances
obj1 = api_fetch()
obj2 = database_fetch()
obj3 = s3_fetch()

# Grouping them together
fetchers = [obj1, obj2, obj3]

# Executing polymorphism via a loop
for fetcher in fetchers:
    fetcher.fetch()