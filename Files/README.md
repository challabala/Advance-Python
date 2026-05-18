# Files (Sample Data)

This folder stores small datasets that some examples read with Python/Pandas.

## Real-world note

In production, data usually comes from:
- databases (Postgres/MySQL)
- object storage (S3/GCS/Azure Blob)
- streams/queues (Kafka)
- APIs

These small files are just for practicing reading/parsing and schema checking.

## Contents

- `orders.csv`
- `orders.tsv`
- `orders.json`
- `orders.parquet`
- `1_preview_orders.py` — quick preview of each file with Pandas.

Parquet reading needs an extra dependency:

```powershell
python -m pip install pyarrow
```

## Tip

Prefer building file paths relative to the repo root using `pathlib.Path` instead of hardcoding absolute paths.

## Run

```powershell
python .\Files\1_preview_orders.py
```
