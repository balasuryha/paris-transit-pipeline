import argparse
from pathlib import Path
import subprocess
import sys

import boto3

from download_gtfs import download_and_extract


parser = argparse.ArgumentParser()
parser.add_argument("--bucket", required=True)
parser.add_argument("--feed", type=Path)
args = parser.parse_args()

feed = args.feed or download_and_extract()

def run_script(script, *arguments):
    subprocess.run(
        [sys.executable, f"scripts/{script}", *map(str, arguments)],
        check=True,
    )

print("Validating feed")
run_script("validate_feed.py", feed)

print("Converting stop times")
run_script("convert_stop_times.py", feed)

print("Uploading Parquet")
run_script("upload_parquet.py", Path("data/processed") / feed.name,
           "--bucket", args.bucket)

print("Uploading reference files")
s3 = boto3.client("s3", region_name="eu-west-3")

for name in ["routes", "trips", "stops", "calendar", "calendar_dates"]:
    filename = f"{name}.txt"
    key = f"versions/{feed.name}/reference/{name}/{filename}"
    s3.upload_file(str(feed / filename), args.bucket, key)

print(f"Pipeline completed for {feed.name}")