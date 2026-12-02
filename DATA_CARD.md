# Data Card

## 1. Purpose

This study compares Daymet daily maximum temperature
with ECCC station observations at Algonquin Park East
Gate, Ontario, Canada, from 2005 to 2025.

The comparison evaluates whether Daymet temperature
data are suitable for the Algonquin Park fall-colour
prediction project, particularly during autumn.

## 2. Data sources

### Daymet

- Provider: ORNL DAAC / NASA
- Dataset: Daymet Daily Surface Weather Data
- Version: 4 R1
- Software version: 4.0
- Variable: tmax
- Unit: degrees Celsius
- Spatial resolution: 1 km
- Temporal resolution: Daily
- Format: CSV
- Tile: 12111
- Grid elevation: 406 m
- DOI: https://doi.org/10.3334/ORNLDAAC/2129
- Access tool: https://doi.org/10.3334/ORNLDAAC/2361

### ECCC

- Provider: Environment and Climate Change Canada
- Product: MSC GeoMet Climate Daily Observations
- Collection: climate-daily
- Station: ALGONQUIN PARK EAST GATE
- Climate ID: 6080192
- Station ID: 42967
- Variable: MAX_TEMPERATURE
- Quality flag: MAX_TEMPERATURE_FLAG
- Unit: degrees Celsius
- Temporal resolution: Daily
- Format: GeoJSON
- Station elevation: 397 m
- Time zone: EST
- Version: Live API snapshot; no numbered release
- Source: https://api.weather.gc.ca/
- Schema: https://api.weather.gc.ca/collections/climate-daily/schema

## 3. Spatial and temporal coverage

- Latitude: 45.53333333333333 N
- Longitude: 78.26666666666667 W
- Start date: 2005-01-01
- End date: 2025-12-31
- Candidate years: 21
- Elevation difference: 9 m

Daymet was requested at the station coordinates.
The distance between the request point and the
station is zero, but the exact distance to the
selected grid-cell centre was not established.

## 4. Retrieval and provenance

Data were retrieved programmatically using:

    python src/fetch_tmax.py

Access date(s), UTC: 2026-12-02

HTTP client: requests 2.34.2

The original files are stored in data/raw/.
Existing raw files are not overwritten.

Exact API URLs, UTC retrieval timestamps and
SHA-256 checksums are recorded in
data/raw/REQUESTS.jsonl.

## 5. Retrieval checks

| Check | Daymet | ECCC |
|---|---:|---:|
| Expected records | 7665 | 7670 |
| Retrieved records | 7665 | 7670 |
| Missing numeric values | 0 | 101 |
| Duplicate dates | 0 | 0 |

Daymet uses a 365-day calendar and omits
December 31 in leap years.

The Daymet CSV header confirms that tmax is
reported in degrees Celsius. ECCC daily maximum
temperature is also reported in degrees Celsius.
No unit conversion was required.

An independent Daymet API request returned
-1.30 degrees Celsius for 2005-01-01, matching
the original downloaded value exactly.

All 23 original file checksums were verified
successfully.

Verification results are recorded in
results/retrieval_verification.json.

## 6. Quality control and processing

Missing temperature values were excluded.

ECCC observations marked M (missing) or
E (estimated) were excluded. Estimated values
were removed as a conservative quality-control
decision.

Each dataset was required to contain at least
90 percent valid daily values per calendar year.

All 21 years satisfied this requirement.
A total of 7541 valid daily pairs were retained.

No missing values were interpolated.

The two datasets were paired by reported
calendar date. No time shift was applied because
the exact station-specific daily observation
boundary was not established.

## 7. Licences and redistribution

### Daymet

Daymet is openly available under the NASA
Earthdata Data Use Guidance.

Data may be reused and redistributed openly.
The original dataset and provider are cited.

Policy:
https://earthdata.nasa.gov/earth-observation-data/data-use-guidance

### ECCC

Open Government Licence - Canada:

https://open.canada.ca/en/open-government-licence-canada

The licence permits copying, redistribution and
adaptation with appropriate attribution.

Contains information licensed under the
Open Government Licence - Canada.

Both datasets are included in this repository
for offline reproduction. Their original terms
remain applicable. The repository code licence
does not replace the data licences.

No confidential data or credentials are included.

## 8. Known limitations

- Daymet represents a gridded estimate, whereas
  ECCC represents observations at one station.
- The grid elevation is 9 m higher than the
  station elevation.
- Differences in daily observation boundaries
  may affect individual daily comparisons.
- Daymet uses station observations as model inputs.
  Whether this particular station contributed to
  Daymet was not established.
- The comparison therefore demonstrates agreement,
  not necessarily independent validation.
- Results from one station cannot establish
  accuracy throughout Algonquin Park.
- Agreement in maximum temperature does not
  directly establish fall-colour prediction accuracy.

## 9. References

Thornton, M. M., et al. (2022).
Daymet: Daily Surface Weather Data on a 1-km
Grid for North America, Version 4 R1.
ORNL DAAC.
https://doi.org/10.3334/ORNLDAAC/2129

Environment and Climate Change Canada.
MSC GeoMet Climate Daily Observations.
https://api.weather.gc.ca/collections/climate-daily

ECCC climate data documentation:
https://eccc-msc.github.io/open-data/msc-data/climate_obs/readme_climateobs_en/

## 10. File-level retrieval records

### daymet_algonquin_tmax_2005_2025.csv

- Retrieved UTC: 2026-12-02T00:46:32.331803+00:00
- Client: requests 2.34.2
- Request URL: https://daymet.ornl.gov/single-pixel/api/data?lat=45.53333333333333&lon=-78.26666666666667&vars=tmax&start=2005-01-01&end=2025-12-31
- SHA-256: `e639a6ddee1b02d7b9ecae695f1c68bf8c5f1f938e3a04ff2130895221cbd32f`

### eccc_algonquin_station.json

- Retrieved UTC: 2026-12-02T00:46:32.668669+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-stations/items?CLIMATE_IDENTIFIER=6080192&f=json
- SHA-256: `622a2e29f2e09ae712f14ccc2143be7b7cd009f1d306e7ec3f8198300980c4f9`

### eccc_algonquin_tmax_2005.json

- Retrieved UTC: 2026-12-02T00:46:33.123076+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2005-01-01%2F2005-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `c587f9df6fc94fc37257e67b1829ad2b9f3c1faf8ee984fd0f04470f232b9a7b`

### eccc_algonquin_tmax_2006.json

- Retrieved UTC: 2026-12-02T00:46:33.468966+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2006-01-01%2F2006-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `ff416320e02728d6c60e3653946f084817d3ce7547d490a47368357dbc9ba22b`

### eccc_algonquin_tmax_2007.json

- Retrieved UTC: 2026-12-02T00:46:33.790555+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2007-01-01%2F2007-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `142735744565e05549e2354473189be712b29352b93a7e904ef3e045f9ae1c39`

### eccc_algonquin_tmax_2008.json

- Retrieved UTC: 2026-12-02T00:46:34.158489+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2008-01-01%2F2008-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `b23ef7db6370232d6b3153a9a7f771f51c87df73c239434715f881b319843d3c`

### eccc_algonquin_tmax_2009.json

- Retrieved UTC: 2026-12-02T00:46:34.955837+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2009-01-01%2F2009-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `801cb49a3e45cda6854fa45e17da127ec6d00d5319134039b8136b283a5a691c`

### eccc_algonquin_tmax_2010.json

- Retrieved UTC: 2026-12-02T00:46:35.736430+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2010-01-01%2F2010-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `3527d3665a951ddf84db335d5bf8f5bf93495640d70b42e24afe34a3ed967a4b`

### eccc_algonquin_tmax_2011.json

- Retrieved UTC: 2026-12-02T00:46:36.425371+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2011-01-01%2F2011-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `7a1c9af8dd01e20f523195485ff9cb933fcb070fb954090715ba16b4e4c6eaf1`

### eccc_algonquin_tmax_2012.json

- Retrieved UTC: 2026-12-02T00:46:37.282801+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2012-01-01%2F2012-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `df49c22e56ff418f85864728ca19e61af41408cd58c154968b7888a4cde64064`

### eccc_algonquin_tmax_2013.json

- Retrieved UTC: 2026-12-02T00:46:38.054191+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2013-01-01%2F2013-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `019911fdf5dc0e100ce43c8334912c55cd76bddf6710140bb2113b48fcd3774c`

### eccc_algonquin_tmax_2014.json

- Retrieved UTC: 2026-12-02T00:46:38.867211+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2014-01-01%2F2014-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `220c05a231ca7824b1fe23b8c95bbea138042e727483b7d3b46f6766b0b4fac3`

### eccc_algonquin_tmax_2015.json

- Retrieved UTC: 2026-12-02T00:46:39.843560+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2015-01-01%2F2015-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `3239b41d833292041d8e6b0cd7fec4da1e7611748e51690fbd3b6f26c4ab983e`

### eccc_algonquin_tmax_2016.json

- Retrieved UTC: 2026-12-02T00:46:40.676405+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2016-01-01%2F2016-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `aa1fe2b7b209ecaca612dadbb307293eae8c0f728021c05ae171f2b60ec36ea2`

### eccc_algonquin_tmax_2017.json

- Retrieved UTC: 2026-12-02T00:46:41.558333+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2017-01-01%2F2017-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `e1f62585b126c3fd4d68db094273cd6575d76914a6f872e5690248d86ed5d9a7`

### eccc_algonquin_tmax_2018.json

- Retrieved UTC: 2026-12-02T00:46:42.478425+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2018-01-01%2F2018-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `6ea90660b9aa20893026405359ea7ad78a8d933198fa623ce7264553f39d9ff6`

### eccc_algonquin_tmax_2019.json

- Retrieved UTC: 2026-12-02T00:46:43.445944+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2019-01-01%2F2019-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `072ebf9206145e6f180609f1a80b7fad12363bc6c367e980ed32885915e0fada`

### eccc_algonquin_tmax_2020.json

- Retrieved UTC: 2026-12-02T00:46:44.394429+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2020-01-01%2F2020-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `eaf38dfea2c29629c9b4068f3bc7169e84054b8216d7b0cc28fa6e3274d780d9`

### eccc_algonquin_tmax_2021.json

- Retrieved UTC: 2026-12-02T00:46:45.315796+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2021-01-01%2F2021-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `564753a1bcdbe414bd1a535087cf972cbade7a4eafe745a1304724c51f712371`

### eccc_algonquin_tmax_2022.json

- Retrieved UTC: 2026-12-02T00:46:46.251768+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2022-01-01%2F2022-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `20157962ff4c05bacbeabda0ac1726e185547e6697895ecb3b61c9b654a5994c`

### eccc_algonquin_tmax_2023.json

- Retrieved UTC: 2026-12-02T00:46:47.179982+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2023-01-01%2F2023-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `49419cf19a092bb2ac3fc9fe4947c4fc7fa92165a70dc96971690b88562e95a3`

### eccc_algonquin_tmax_2024.json

- Retrieved UTC: 2026-12-02T00:46:48.136659+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2024-01-01%2F2024-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `8d7f94bba4fbef4b9e6d68abb6f1042962642a36ccc936b96d35539ec90085d6`

### eccc_algonquin_tmax_2025.json

- Retrieved UTC: 2026-12-02T00:46:49.052680+00:00
- Client: requests 2.34.2
- Request URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2025-01-01%2F2025-12-31&properties=LOCAL_DATE%2CMAX_TEMPERATURE%2CMAX_TEMPERATURE_FLAG&sortby=LOCAL_DATE&limit=1000&f=json
- SHA-256: `3440191525e30eb04d78cc54bd11b418e9adeceea4c4048d170b664a4493fb43`

