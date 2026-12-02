
import requests
import json
import hashlib
from pathlib import Path
from datetime import datetime, timezone

# Study site
LAT = 45.53333333333333
LON = -78.26666666666667
STATION_ID = "6080192"
START_YEAR = 2005
END_YEAR = 2025

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)


# Save raw data and record retrieval information
def fetch_file(url, params, filename):

    path = RAW / filename

    if path.exists():
        print("Using existing file:", filename)
        return path

    response = requests.get(
        url, params=params, timeout=180
    )
    response.raise_for_status()

    path.write_bytes(response.content)

    record = {
        "file": filename,
        "url": response.url,
        "retrieved_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "client": "requests " + requests.__version__,
        "sha256": hashlib.sha256(
            response.content
        ).hexdigest()
    }

    with open(
        RAW / "REQUESTS.jsonl", "a", encoding="utf-8"
    ) as f:
        f.write(json.dumps(record) + "\n")

    print("Downloaded:", filename)
    return path


# 1. Download Daymet daily maximum temperature

daymet_url = (
    "https://daymet.ornl.gov/single-pixel/api/data"
)

fetch_file(
    daymet_url,
    {
        "lat": LAT,
        "lon": LON,
        "vars": "tmax",
        "start": f"{START_YEAR}-01-01",
        "end": f"{END_YEAR}-12-31"
    },
    "daymet_algonquin_tmax_2005_2025.csv"
)


# 2. Download ECCC station metadata

fetch_file(
    "https://api.weather.gc.ca/collections/"
    "climate-stations/items",
    {
        "CLIMATE_IDENTIFIER": STATION_ID,
        "f": "json"
    },
    "eccc_algonquin_station.json"
)


# 3. Download ECCC daily maximum temperature

eccc_url = (
    "https://api.weather.gc.ca/collections/"
    "climate-daily/items"
)

for year in range(START_YEAR, END_YEAR + 1):

    fetch_file(
        eccc_url,
        {
            "CLIMATE_IDENTIFIER": STATION_ID,
            "datetime": f"{year}-01-01/{year}-12-31",
            "properties": (
                "LOCAL_DATE,MAX_TEMPERATURE,"
                "MAX_TEMPERATURE_FLAG"
            ),
            "sortby": "LOCAL_DATE",
            "limit": 1000,
            "f": "json"
        },
        f"eccc_algonquin_tmax_{year}.json"
    )

print("\nData retrieval completed.")
