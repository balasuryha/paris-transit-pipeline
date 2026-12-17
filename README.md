# Paris Transit Data Pipeline

A learning project that processes Île-de-France public transport schedules
with Python, Amazon S3, and Amazon Athena.

## Goal

Validate GTFS source files, upload them to Amazon S3, convert the full
stop-times file to compressed Parquet, and query the schedule with Athena SQL.

## Data source

Île-de-France Mobilités open data:
https://www.iledefrance-mobilites.fr/en/open-data

The feed includes routes, trips, stops, stop times, and service calendars.

## Tools

- Python
- pandas
- PyArrow
- boto3
- Amazon S3
- Amazon Athena
- SQL

## Project structure

- `data/raw/IDFM-gtfs/` — downloaded and extracted GTFS files
- `data/sample/` — 100,000-row stop-times sample
- `data/processed/stop_times/` — generated Parquet output
- `scripts/upload_gtfs.py` — validates and uploads reference files and sample
- `scripts/convert_stop_times.py` — converts full stop times to Parquet

Local data and virtual environments are excluded from Git.

## Set up

Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas pyarrow boto3