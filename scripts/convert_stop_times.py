from pathlib import Path
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

source = Path("data/raw/IDFM-gtfs/stop_times.txt")
output = Path("data/processed/stop_times")
output.mkdir(parents=True, exist_ok=True)
parquet_file = output / "stop_times.parquet"

columns = [
    "trip_id",
    "arrival_time",
    "departure_time",
    "stop_id",
    "stop_sequence",
]

writer = None
total_rows = 0

try:
    for chunk in pd.read_csv(
        source,
        sep=",",
        usecols=columns,
        dtype=str,
        chunksize=100_000,
    ):
        table = pa.Table.from_pandas(chunk, preserve_index=False)

        if writer is None:
            writer = pq.ParquetWriter(
                parquet_file,
                table.schema,
                compression="snappy",
            )

        writer.write_table(table)
        total_rows += len(chunk)
        print(f"Converted {total_rows:,} rows")

finally:
    if writer is not None:
        writer.close()

print(f"Saved {total_rows:,} rows to {parquet_file}")
print(f"Parquet size: {parquet_file.stat().st_size / (1024**3):.2f} GB")
