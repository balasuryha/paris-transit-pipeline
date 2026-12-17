from pathlib import Path
import csv

import boto3

BUCKET = "paris-transit-pipeline-021891578784"

FILES = {
    "data/sample/stop_times_sample.csv": (
        "sample/stop_times/stop_times_sample.csv",
        ["trip_id", "arrival_time", "departure_time", "start_pickup_drop_off_window",
         "end_pickup_drop_off_window", "stop_id", "stop_sequence", "pickup_type",
         "drop_off_type", "local_zone_id", "stop_headsign", "timepoint",
         "pickup_booking_rule_id", "drop_off_booking_rule_id"],
    ),
    "data/raw/IDFM-gtfs/routes.txt": (
        "reference/routes/routes.txt",
        ["route_id", "agency_id", "route_short_name", "route_long_name", "route_desc",
         "route_type", "route_url", "route_color", "route_text_color", "route_sort_order"],
    ),
    "data/raw/IDFM-gtfs/trips.txt": (
        "reference/trips/trips.txt",
        ["route_id", "service_id", "trip_id", "trip_headsign", "trip_short_name",
         "direction_id", "block_id", "shape_id", "wheelchair_accessible", "bikes_allowed"],
    ),
    "data/raw/IDFM-gtfs/stops.txt": (
        "reference/stops/stops.txt",
        ["stop_id", "stop_code", "stop_name", "stop_desc", "stop_lon", "stop_lat",
         "zone_id", "stop_url", "location_type", "parent_station", "stop_timezone",
         "level_id", "wheelchair_boarding", "platform_code", "stop_access"],
    ),
    "data/raw/IDFM-gtfs/calendar.txt": (
        "reference/calendar/calendar.txt",
        ["service_id", "monday", "tuesday", "wednesday", "thursday", "friday",
         "saturday", "sunday", "start_date", "end_date"],
    ),
    "data/raw/IDFM-gtfs/calendar_dates.txt": (
        "reference/calendar_dates/calendar_dates.txt",
        ["service_id", "date", "exception_type"],
    ),
}

# Validate all input files and count their data rows before uploading.
for source, (_, expected_header) in FILES.items():
    path = Path(source)
    if not path.is_file():
        raise FileNotFoundError(f"Required file not found: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        header = next(reader, None)
        if header != expected_header:
            raise ValueError(f"Unexpected columns in {path}: {header}")
        row_count = sum(1 for _ in reader)

    if row_count == 0:
        raise ValueError(f"No data rows found in {path}")

    size_mb = path.stat().st_size / (1024 * 1024)
    print(f"Validated {path}: {row_count:,} rows, {size_mb:.2f} MB")

s3 = boto3.client("s3", region_name="eu-west-3")

for source, (key, _) in FILES.items():
    print(f"Uploading {source} -> s3://{BUCKET}/{key}")
    s3.upload_file(source, BUCKET, key)

print("Validation and uploads completed successfully.")
