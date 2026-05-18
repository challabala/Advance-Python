from __future__ import annotations

from pathlib import Path

import pandas as pd


def main() -> None:
    files_dir = Path(__file__).resolve().parent

    print("\nCSV:")
    print(pd.read_csv(files_dir / "orders.csv").head())

    print("\nTSV:")
    print(pd.read_csv(files_dir / "orders.tsv", sep="\t").head())

    print("\nJSON:")
    print(pd.read_json(files_dir / "orders.json").head())

    print("\nPARQUET:")
    try:
        print(pd.read_parquet(files_dir / "orders.parquet").head())
    except ImportError:
        print("Missing parquet engine. Install: python -m pip install pyarrow")


if __name__ == "__main__":
    main()
