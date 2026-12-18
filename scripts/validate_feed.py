from pathlib import Path
import csv
import sys

feed = Path(sys.argv[1])

required_columns = {
    "routes.txt": ["route_id", "route_short_name"],
    "trips.txt": ["route_id", "service_id", "trip_id"],
    "stops.txt": ["stop_id", "stop_name"],
    "stop_times.txt": ["trip_id", "stop_id", "stop_sequence"],
    "calendar.txt": ["service_id", "start_date", "end_date"],
    "calendar_dates.txt": ["service_id", "date", "exception_type"],
}

for filename, columns in required_columns.items():
    path = feed / filename

    if not path.is_file():
        raise FileNotFoundError(f"Missing file: {filename}")

    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        header = next(reader, [])
        first_row = next(reader, None)

    missing = [column for column in columns if column not in header]

    if missing:
        raise ValueError(f"{filename} missing columns: {missing}")

    if not first_row:
        raise ValueError(f"{filename} is empty")

    print(f"PASS: {filename}")

print("Feed validation completed successfully.")