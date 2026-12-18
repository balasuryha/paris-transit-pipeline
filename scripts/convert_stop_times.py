from pathlib import Path
import sys

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

feed = Path(sys.argv[1])
source = feed / "stop_times.txt"

output = Path("data/processed") / feed.name
output.mkdir(parents=True, exist_ok=True)

parquet_file = output / "stop_times.parquet"
partial_file = output / "stop_times.parquet.partial"

# Read all column names from the source file.
columns = pd.read_csv(source, nrows=0).columns.tolist()
schema = pa.schema([(column, pa.string()) for column in columns])

total_rows = 0

try:
    with pq.ParquetWriter(
        partial_file, schema, compression="snappy"
    ) as writer:

        for chunk in pd.read_csv(
            source,
            dtype=str,
            keep_default_na=False,
            chunksize=100_000,
        ):
            table = pa.Table.from_pandas(
                chunk,
                schema=schema,
                preserve_index=False,
            )

            writer.write_table(table)
            total_rows += len(chunk)
            print(f"Converted {total_rows:,} rows")

    partial_file.replace(parquet_file)

except Exception:
    partial_file.unlink(missing_ok=True)
    raise

print(f"Saved {total_rows:,} rows")
print(f"Columns: {len(columns)}")
print(f"Column names: {columns}")
print(f"Size: {parquet_file.stat().st_size / 1024**2:.2f} MB")
print(f"Output: {parquet_file}")