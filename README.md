# CEE 9535 Assignment 4

## Daily Maximum Temperature Comparison in Algonquin Park

This study evaluates Daymet V4 R1 daily maximum
temperature against ECCC station observations at
Algonquin Park East Gate, Ontario, Canada.

The purpose is to assess the suitability of Daymet
temperature data for the Algonquin Park fall-colour
prediction project.

## 1. Study Information

- Station: Algonquin Park East Gate
- Climate ID: 6080192
- Study period: 2005-2025
- Variable: Daily maximum temperature (Tmax)
- Unit: Degrees Celsius
- Eligible years: 21
- Paired daily observations: 7541

## 2. Environment Setup

Python 3.12 is recommended.

Clone the repository and open a terminal in its
root directory.

### Windows PowerShell

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

### macOS / Linux

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt

Jupyter Notebook is not required to reproduce
the analysis.

## 3. Reproduce the Analysis

On Windows:

    .\run.bat

On macOS or Linux:

    bash run.sh

Alternatively, using the configured Python environment:

    python src/run_workflow.py

The workflow reads the committed raw data,
checks data completeness, aligns observations,
calculates statistics and generates figures.

No internet connection is required after the
environment has been installed.

The standalone analysis took 2.32 seconds
during the initial Windows test. The complete workflow, including checksum verification, took 2.48 seconds.

## 4. Expected Outputs

Processed data:

- data/processed/annual_completeness.csv
- data/processed/paired_tmax.csv

Statistical results:

- results/tmax_statistics.csv
- results/monthly_tmax.csv
- results/autumn_tmax.csv

Figures:

- figures/tmax_comparison.png
- figures/tmax_seasonal_cycle.png

## 5. Expected Results

| Statistic | Value |
|---|---:|
| Eligible years | 21 |
| Paired days | 7541 |
| Mean ECCC Tmax (deg C) | 10.7390 |
| Mean Daymet Tmax (deg C) | 10.6766 |
| Bias (deg C) | -0.0624 |
| Bootstrap CI lower (deg C) | -0.1009 |
| Bootstrap CI upper (deg C) | -0.0253 |
| Pearson correlation | 0.9988 |
| RMSE (deg C) | 0.5969 |
| Autumn bias (deg C) | -0.0446 |
| Autumn RMSE (deg C) | 0.4551 |
| Autumn Pearson correlation | 0.9986 |

## 6. Methods

Years were retained when both datasets contained
at least 90 percent valid daily observations.

Missing and estimated station observations were
excluded. No missing values were interpolated.

Data were paired by reported calendar date.

The bias confidence interval was calculated
using 2000 bootstrap samples, resampling whole
years with replacement.

Random seed: 9535.

### Quality flags and calendar alignment

The study period contains 7,670 Gregorian calendar
days, including five leap years.

Daymet uses a 365-day calendar. February 29 is
retained in leap years, while December 31 is omitted.
Consequently, Daymet contains 7,665 daily records.

ECCC contains 7,670 daily records, including
101 missing temperature values.

Observations flagged M (missing) or E (estimated)
are excluded. Missing flags are not counted twice.
Estimated values are excluded as a conservative
quality-control decision.

After excluding missing and estimated observations,
7,546 valid ECCC observations remain.

Pairing the two datasets by calendar date removes
five additional unmatched dates, leaving 7,541
valid daily pairs.

Both datasets satisfy the 90 percent annual
completeness requirement for all 21 years.

No missing temperatures are interpolated and no
date shifting is applied.

## 7. Retrieve Original Data

The original data are already included in the
repository.

To download missing raw input files:

    python src/fetch_tmax.py

Internet access is required for data retrieval.

Existing raw files are not overwritten.

## 8. Verify Data Integrity

    python src/verify_checksums.py

All 23 project raw data files should pass
SHA-256 verification.

Exact API requests, retrieval timestamps and
checksums are documented in:

    data/raw/REQUESTS.jsonl

Further information is available in DATA_CARD.md.

## 9. Main Project Scripts

- src/fetch_tmax.py: Data retrieval
- src/analysis_tmax.py: Offline analysis
- src/verify_checksums.py: Data integrity checks

The repository was adapted from the instructor's
CEE 9535 Assignment 4 starter repository.
The original example files are not required
for the Tmax analysis.

## 10. Sources and Licence

Daymet V4 R1:
https://doi.org/10.3334/ORNLDAAC/2129

ECCC MSC GeoMet:
https://api.weather.gc.ca/

ECCC data are distributed under the Open
Government Licence - Canada.

The source code retains the MIT licence.

ChatGPT was used to assist with trouble shooting

## Acknowledgements

This repository was adapted from the original
CEE 9535 Assignment 4 starter repository
provided by Reza Najafi, Western University.

Original repository:
https://github.com/Western-HydroClimEX/cee9535-assignment4-starter


## Version 1.1 - Peer-review improvements

Following the reproduction feedback from Owen
Donnelly, three improvements were implemented:

1. Automatic reporting of total workflow runtime.
2. Clarification of ECCC quality flags and Daymet
   calendar handling.
3. Automated numerical comparison against the
   archived v1.0 reference results.

The reference results are stored in
`results/baseline_v1.0/` and were extracted from
the original v1.0 Git tag.

Relative tolerance: 1e-8.
Absolute tolerance: 1e-10.
Counts and month indices must match exactly.

All 75 numerical values passed the validation.
The local Windows workflow completed in
6.362 seconds, excluding environment setup.

The original raw data, scientific methods and
research conclusions remain unchanged.

The original v1.0 tag is preserved.
