from pathlib import Path
import argparse

import boto3

parser = argparse.ArgumentParser()
parser.add_argument("folder", type=Path)
parser.add_argument("--bucket", required=True)
args = parser.parse_args()

file = args.folder / "stop_times.parquet"

if not file.is_file():
    raise FileNotFoundError(f"Missing file: {file}")

key = f"versions/{args.folder.name}/stop_times/stop_times.parquet"

s3 = boto3.client("s3", region_name="eu-west-3")
s3.upload_file(str(file), args.bucket, key)

print(f"Uploaded to s3://{args.bucket}/{key}")