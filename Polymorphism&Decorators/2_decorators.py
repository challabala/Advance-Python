def my_decorator(fix):
    def main(*args):
        print("Before calling function.")
        res = fix(*args)
        print("After calling function.")
        return res
    return main


@my_decorator
def fetch_data(url:str,path:str):
    return f"Fetching data from {url} and saving to {path}"


res = fetch_data("http:://balaji/challa","D:/folders/files")
print(res)