"""
CEE 9535 Assignment 4

Daily maximum temperature comparison
Algonquin Park East Gate, 2005-2025

Daymet V4 R1 versus ECCC observations

Adapted from the instructor's starter repository.
Runs offline using committed raw input files.
"""

import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

# Resolve paths relative to the repository
ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)

# Replace notebook display with standard output
display = print



import pandas as pd
import numpy as np
import json
from pathlib import Path

RAW = Path("data/raw")

# 1. Read Daymet data
daymet_path = RAW / "daymet_algonquin_tmax_2005_2025.csv"

lines = daymet_path.read_text(encoding="utf-8-sig").splitlines()

header_row = next(
    i for i, line in enumerate(lines)
    if line.strip().startswith("year,yday")
)

print("DAYMET METADATA")
print("\n".join(lines[:header_row + 1]))

daymet = pd.read_csv(
    daymet_path,
    skiprows=header_row
)

daymet.columns = daymet.columns.str.strip()

tmax_col = next(
    col for col in daymet.columns
    if col.lower().startswith("tmax")
)

daymet = daymet.rename(
    columns={tmax_col: "Tmax_Daymet"}
)

daymet["Date"] = (
    pd.to_datetime(
        daymet["year"].astype(str) + "-01-01"
    )
    + pd.to_timedelta(daymet["yday"] - 1, unit="D")
)

daymet["Tmax_Daymet"] = pd.to_numeric(
    daymet["Tmax_Daymet"], errors="coerce"
).replace(-9999, np.nan)

daymet = daymet[["Date", "Tmax_Daymet"]]

# 2. Read ECCC data
records = []

for year in range(2005, 2026):

    path = RAW / f"eccc_algonquin_tmax_{year}.json"

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    for feature in data["features"]:
        records.append(feature["properties"])

eccc = pd.DataFrame(records)

eccc = eccc.rename(columns={
    "LOCAL_DATE": "Date",
    "MAX_TEMPERATURE": "Tmax_ECCC",
    "MAX_TEMPERATURE_FLAG": "Flag"
})

eccc["Date"] = pd.to_datetime(
    eccc["Date"].astype(str).str[:10]
)

eccc["Tmax_ECCC"] = pd.to_numeric(
    eccc["Tmax_ECCC"], errors="coerce"
).replace(-9999, np.nan)

eccc = eccc[["Date", "Tmax_ECCC", "Flag"]]

# 3. Basic data checks
print("\nDATA RETRIEVAL CHECK")

summary = pd.DataFrame({
    "Dataset": ["Daymet", "ECCC"],
    "Expected Records": [7665, 7670],
    "Actual Records": [len(daymet), len(eccc)],
    "Missing Tmax": [
        daymet["Tmax_Daymet"].isna().sum(),
        eccc["Tmax_ECCC"].isna().sum()
    ],
    "Duplicate Dates": [
        daymet["Date"].duplicated().sum(),
        eccc["Date"].duplicated().sum()
    ],
    "First Date": [
        daymet["Date"].min(),
        eccc["Date"].min()
    ],
    "Last Date": [
        daymet["Date"].max(),
        eccc["Date"].max()
    ]
})

display(summary)

# 4. Check ECCC quality flags
print("\nECCC QUALITY FLAGS")

display(
    eccc["Flag"]
    .fillna("(No flag)")
    .replace("", "(No flag)")
    .value_counts()
    .to_frame("Count")
)

# 5. Preview datasets
print("\nDAYMET DATA")
display(daymet.head())

print("\nECCC DATA")
display(eccc.head())

# Annual completeness check and data alignment

# 1. Remove flagged or missing observations
eccc_clean = eccc.copy()

eccc_clean["Flag"] = (
    eccc_clean["Flag"]
    .fillna("")
    .astype(str)
    .str.strip()
    .str.upper()
)

eccc_clean.loc[
    eccc_clean["Flag"] != "",
    "Tmax_ECCC"
] = np.nan

# 2. Create a complete calendar
calendar = pd.DataFrame({
    "Date": pd.date_range(
        "2005-01-01",
        "2025-12-31",
        freq="D"
    )
})

# 3. Align both datasets
aligned = calendar.merge(
    daymet,
    on="Date",
    how="left",
    validate="one_to_one"
).merge(
    eccc_clean[["Date", "Tmax_ECCC"]],
    on="Date",
    how="left",
    validate="one_to_one"
)

aligned["Year"] = aligned["Date"].dt.year

aligned["Paired"] = (
    aligned["Tmax_Daymet"].notna()
    & aligned["Tmax_ECCC"].notna()
)

# 4. Calculate annual completeness
annual = aligned.groupby("Year").agg(
    Expected_Days=("Date", "size"),
    Daymet_Valid=("Tmax_Daymet", "count"),
    ECCC_Valid=("Tmax_ECCC", "count"),
    Paired_Days=("Paired", "sum")
)

annual["Daymet_Completeness"] = (
    annual["Daymet_Valid"]
    / annual["Expected_Days"] * 100
)

annual["ECCC_Completeness"] = (
    annual["ECCC_Valid"]
    / annual["Expected_Days"] * 100
)

# 5. Apply the 90% completeness rule
annual["Eligible"] = (
    (annual["Daymet_Completeness"] >= 90)
    & (annual["ECCC_Completeness"] >= 90)
)

print("ANNUAL DATA COMPLETENESS")

display(annual.round(2))

# 6. Select eligible years
eligible_years = annual.index[
    annual["Eligible"]
].tolist()

excluded_years = annual.index[
    ~annual["Eligible"]
].tolist()

# 7. Keep valid paired observations
paired = aligned[
    aligned["Year"].isin(eligible_years)
    & aligned["Paired"]
].copy()

paired["Month"] = paired["Date"].dt.month

paired["Difference"] = (
    paired["Tmax_Daymet"]
    - paired["Tmax_ECCC"]
)

# 8. Final summary
print("\nDATA ALIGNMENT SUMMARY")
print("Candidate years:", len(annual))
print("Eligible years:", len(eligible_years))
print("Excluded years:", excluded_years)
print("Total paired days:", len(paired))
print("First paired date:", paired["Date"].min())
print("Last paired date:", paired["Date"].max())

assert len(eligible_years) >= 5
assert paired["Date"].is_unique
assert not paired[
    ["Tmax_Daymet", "Tmax_ECCC"]
].isna().any().any()

# 9. Save processed data
PROCESSED = Path("data/processed")
PROCESSED.mkdir(parents=True, exist_ok=True)

annual.to_csv(
    PROCESSED / "annual_completeness.csv"
)

paired.to_csv(
    PROCESSED / "paired_tmax.csv",
    index=False
)

print("\nProcessed data saved successfully.")

display(paired.head(10))

# Task 3: Statistical comparison

import numpy as np
import pandas as pd
from pathlib import Path

SEED = 9535
B = 2000

obs = paired["Tmax_ECCC"].to_numpy()
grid = paired["Tmax_Daymet"].to_numpy()

error = grid - obs

# 1. Basic statistics

mean_obs = np.mean(obs)
mean_grid = np.mean(grid)

bias = np.mean(error)

pearson = np.corrcoef(obs, grid)[0, 1]

rmse = np.sqrt(np.mean(error ** 2))


# 2. Bootstrap confidence interval
# Resample whole years instead of individual days

rng = np.random.default_rng(SEED)

yearly = paired.groupby("Year")["Difference"].agg(
    ["sum", "count"]
)

year_sums = yearly["sum"].to_numpy()
year_counts = yearly["count"].to_numpy()

n_years = len(yearly)

bootstrap_bias = np.empty(B)

for i in range(B):

    sampled = rng.integers(
        0, n_years, size=n_years
    )

    bootstrap_bias[i] = (
        year_sums[sampled].sum()
        / year_counts[sampled].sum()
    )

ci_lower, ci_upper = np.percentile(
    bootstrap_bias, [2.5, 97.5]
)


# 3. Statistical comparison table

statistics = pd.DataFrame({
    "Statistic": [
        "Eligible years",
        "Paired days",
        "Mean ECCC",
        "Mean Daymet",
        "Bias (Daymet - ECCC)",
        "Bootstrap CI lower",
        "Bootstrap CI upper",
        "Pearson correlation",
        "RMSE"
    ],
    "Value": [
        n_years,
        len(paired),
        mean_obs,
        mean_grid,
        bias,
        ci_lower,
        ci_upper,
        pearson,
        rmse
    ],
    "Unit": [
        "years",
        "days",
        "deg C",
        "deg C",
        "deg C",
        "deg C",
        "deg C",
        "-",
        "deg C"
    ]
})

print("STATISTICAL COMPARISON")

display(statistics.round(4))


# 4. Monthly temperature comparison

monthly = paired.groupby("Month").agg(
    ECCC_Mean_Tmax=("Tmax_ECCC", "mean"),
    Daymet_Mean_Tmax=("Tmax_Daymet", "mean"),
    Paired_Days=("Date", "count")
)

monthly["Bias"] = (
    monthly["Daymet_Mean_Tmax"]
    - monthly["ECCC_Mean_Tmax"]
)

print("\nMONTHLY TEMPERATURE COMPARISON")

display(monthly.round(3))


# 5. Autumn temperature comparison
# Relevant to the Algonquin fall-colour project

autumn = paired[
    paired["Month"].isin([9, 10, 11])
].copy()

autumn_summary = pd.DataFrame({
    "Statistic": [
        "Paired autumn days",
        "Mean autumn ECCC Tmax",
        "Mean autumn Daymet Tmax",
        "Autumn bias",
        "Autumn RMSE",
        "Autumn Pearson correlation"
    ],
    "Value": [
        len(autumn),
        autumn["Tmax_ECCC"].mean(),
        autumn["Tmax_Daymet"].mean(),
        autumn["Difference"].mean(),
        np.sqrt(
            np.mean(autumn["Difference"] ** 2)
        ),
        autumn["Tmax_ECCC"].corr(
            autumn["Tmax_Daymet"]
        )
    ]
})

print("\nAUTUMN TEMPERATURE COMPARISON")

display(autumn_summary.round(4))


# 6. Save statistical results

RESULTS = Path("results")
RESULTS.mkdir(parents=True, exist_ok=True)

statistics.to_csv(
    RESULTS / "tmax_statistics.csv",
    index=False
)

monthly.to_csv(
    RESULTS / "monthly_tmax.csv"
)

autumn_summary.to_csv(
    RESULTS / "autumn_tmax.csv",
    index=False
)

# 7. Validation checks

assert np.isfinite(
    statistics["Value"]
).all()

assert np.isfinite(
    autumn_summary["Value"]
).all()

assert -1 <= pearson <= 1
assert rmse >= abs(bias) - 1e-12

print("\nStatistical analysis completed successfully.")

# Task 3: Visualization

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from pathlib import Path

FIGURES = Path("figures")
FIGURES.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False
})

# =====================================
# Figure 1: Time series and scatter plot
# =====================================

fig, axes = plt.subplots(
    2, 1, figsize=(12, 10),
    constrained_layout=True
)

# (a) Daily temperature time series

ax = axes[0]

ax.plot(
    aligned["Date"],
    aligned["Tmax_ECCC"].where(aligned["Paired"] & aligned["Year"].isin(eligible_years)),
    color="#264653",
    linewidth=0.7,
    label="ECCC observed"
)

ax.plot(
    aligned["Date"],
    aligned["Tmax_Daymet"].where(aligned["Paired"] & aligned["Year"].isin(eligible_years)),
    color="#E76F51",
    linewidth=0.6,
    alpha=0.75,
    label="Daymet V4 R1"
)

ax.set_title(
    "(a) Daily maximum temperature time series",
    loc="left",
    fontweight="bold"
)

ax.set_xlabel("Year")
ax.set_xlim(pd.Timestamp("2005-01-01"), pd.Timestamp("2025-12-31"))
ax.set_ylabel("Daily maximum temperature (°C)")

ax.xaxis.set_major_locator(
    mdates.YearLocator(2)
)

ax.xaxis.set_major_formatter(
    mdates.DateFormatter("%Y")
)

ax.legend()
ax.grid(alpha=0.2)


# (b) Scatter plot

ax = axes[1]

ax.scatter(
    paired["Tmax_ECCC"],
    paired["Tmax_Daymet"],
    s=8,
    alpha=0.25,
    color="#287271",
    label="Paired daily observations"
)

lower = min(obs.min(), grid.min()) - 2
upper = max(obs.max(), grid.max()) + 2

ax.plot(
    [lower, upper],
    [lower, upper],
    linestyle="--",
    color="#D1495B",
    linewidth=1.5,
    label="1:1 line"
)

ax.set_xlim(lower, upper)
ax.set_ylim(lower, upper)

ax.set_aspect("equal", adjustable="box")

ax.set_xlabel("ECCC observed Tmax (°C)")
ax.set_ylabel("Daymet Tmax (°C)")

ax.set_title(
    "(b) Daymet versus ECCC observations",
    loc="left",
    fontweight="bold"
)

annotation = (
    f"n = {len(paired):,}\n"
    f"Pearson r = {pearson:.4f}\n"
    f"Bias = {bias:.4f} °C\n"
    f"RMSE = {rmse:.4f} °C"
)

ax.text(
    0.04, 0.96,
    annotation,
    transform=ax.transAxes,
    verticalalignment="top",
    bbox={
        "facecolor": "white",
        "edgecolor": "lightgray",
        "alpha": 0.9
    }
)

ax.legend(loc="lower right")
ax.grid(alpha=0.2)

fig.suptitle(
    "Daily Maximum Temperature Comparison\n"
    "Algonquin Park East Gate | Daymet V4 R1 and ECCC | 2005–2025",
    fontsize=14,
    fontweight="bold"
)

fig.savefig(
    FIGURES / "tmax_comparison.png",
    dpi=300,
    bbox_inches="tight"
)


plt.close(fig)


# =====================================
# Figure 2: Seasonal temperature cycle
# =====================================

fig, axes = plt.subplots(
    2, 1,
    figsize=(10, 8),
    constrained_layout=True,
    gridspec_kw={"height_ratios": [2, 1]}
)

months = np.arange(1, 13)

month_labels = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

# (a) Monthly mean Tmax

ax = axes[0]

ax.axvspan(
    8.5, 11.5,
    color="#E9C46A",
    alpha=0.2,
    label="Autumn (Sep–Nov)"
)

ax.plot(
    monthly.index,
    monthly["ECCC_Mean_Tmax"],
    marker="o",
    color="#264653",
    linewidth=2,
    label="ECCC observed"
)

ax.plot(
    monthly.index,
    monthly["Daymet_Mean_Tmax"],
    marker="s",
    linestyle="--",
    color="#E76F51",
    linewidth=1.5,
    label="Daymet V4 R1"
)

ax.set_title(
    "(a) Seasonal cycle of daily maximum temperature",
    loc="left",
    fontweight="bold"
)

ax.set_ylabel("Mean Tmax (°C)")
ax.set_xticks(months, month_labels)
ax.set_xlim(0.5, 12.5)
ax.legend()
ax.grid(alpha=0.2)


# (b) Monthly bias

ax = axes[1]

ax.axvspan(
    8.5, 11.5,
    color="#E9C46A",
    alpha=0.2
)

colors = [
    "#E9A23B" if m in [9, 10, 11]
    else "#457B9D"
    for m in monthly.index
]

ax.bar(
    monthly.index,
    monthly["Bias"],
    color=colors,
    width=0.65
)

ax.axhline(
    0,
    color="black",
    linewidth=0.8
)

ax.set_title(
    "(b) Monthly temperature bias",
    loc="left",
    fontweight="bold"
)

ax.set_xlabel("Month")
ax.set_ylabel("Daymet - ECCC (°C)")
ax.set_xticks(months, month_labels)
ax.set_xlim(0.5, 12.5)
ax.grid(axis="y", alpha=0.2)

fig.suptitle(
    "Seasonal Temperature Comparison\n"
    "Algonquin Park East Gate | Daymet V4 R1 and ECCC | 2005–2025",
    fontsize=14,
    fontweight="bold"
)

fig.savefig(
    FIGURES / "tmax_seasonal_cycle.png",
    dpi=300,
    bbox_inches="tight"
)


plt.close(fig)

# Output validation

for filename in [
    "tmax_comparison.png",
    "tmax_seasonal_cycle.png"
]:
    path = FIGURES / filename

    assert path.exists()
    assert path.stat().st_size > 0

    print("Saved:", path)

print("\nVisualization completed successfully.")



# Verify that all required outputs exist

required_outputs = [
    "data/processed/annual_completeness.csv",
    "data/processed/paired_tmax.csv",
    "results/tmax_statistics.csv",
    "results/monthly_tmax.csv",
    "results/autumn_tmax.csv",
    "figures/tmax_comparison.png",
    "figures/tmax_seasonal_cycle.png"
]

for filename in required_outputs:

    path = Path(filename)

    assert path.is_file(), filename
    assert path.stat().st_size > 0, filename

print("\nAll output validation checks passed.")
print("Analysis completed successfully.")
