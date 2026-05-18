import pandas as pd
from pathlib import Path
class DataExt:
    def __init__(self, file_path: str | Path):
        self.file_path = file_path
    
    def fetch_csv(self,separator:str):
        df = pd.read_csv(self.file_path,sep=separator)
        print(df.head())
    
    def fetch_json(self):
        df = pd.read_json(self.file_path)
        print(df.head())
    
    def fetch_par(self):
        try:
            df = pd.read_parquet(self.file_path)
        except ImportError:
            print("Parquet support requires 'pyarrow' (recommended) or 'fastparquet'.")
            print("Install: python -m pip install pyarrow")
            return
        print(df.head())
        
if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parents[1]
    files_dir = repo_root / "Files"

    obj1 = DataExt(files_dir / "orders.csv")
    obj2 = DataExt(files_dir / "orders.tsv")
    obj3 = DataExt(files_dir / "orders.parquet")
    obj4 = DataExt(files_dir / "orders.json")

    obj1.fetch_csv(",")
    obj2.fetch_csv("\t")
    obj3.fetch_par()
    obj4.fetch_json()
        
        
        


        
    
