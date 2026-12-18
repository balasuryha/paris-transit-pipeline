from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
import shutil
import zipfile


def download_and_extract():
    url = "https://eu.ftp.opendatasoft.com/stif/GTFS/IDFM-gtfs.zip"
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    incoming = Path("data/incoming")
    incoming.mkdir(parents=True, exist_ok=True)

    archive_path = incoming / f"IDFM-gtfs-{timestamp}.zip"
    partial = archive_path.with_suffix(".part")

    try:
        with urlopen(url, timeout=120) as response:
            with partial.open("wb") as file:
                shutil.copyfileobj(response, file)

        if not zipfile.is_zipfile(partial):
            raise ValueError("Invalid ZIP file")

        partial.rename(archive_path)
    finally:
        partial.unlink(missing_ok=True)

    feed_dir = Path("data/feeds") / timestamp
    feed_dir.mkdir(parents=True, exist_ok=False)

    with zipfile.ZipFile(archive_path) as archive:
        archive.extractall(feed_dir)

    print(f"Extracted {feed_dir}")
    return feed_dir


if __name__ == "__main__":
    download_and_extract()