"""
download_era5.py

Run from isolated venv so CDS credentials stay sandboxed.

Downloads ERA5 10-metre wind components (u10, v10) for the
Rameshwaram area for a given year.

Usage (PowerShell, from the project root):

    venv_rameshwaram\\Scripts\\python.exe notebooks\\download_era5.py
    venv_rameshwaram\\Scripts\\python.exe notebooks\\download_era5.py --year 2013 --type hourly --months 01,07
    venv_rameshwaram\\Scripts\\python.exe notebooks\\download_era5.py --year 2014
"""

import os, sys, argparse
import cdsapi

SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR    = os.path.join(PROJECT_DIR, "data")

# -------------------------------------------------------------------
# 1. Parse command-line arguments
# -------------------------------------------------------------------
parser = argparse.ArgumentParser(description="Download ERA5 wind data")
parser.add_argument("--year",    default="2012",   help="Year to download")
parser.add_argument("--type",    default="monthly", choices=["monthly","hourly"],
                    help="monthly means or hourly reanalysis")
parser.add_argument("--months",  default=None,
                    help="Comma-separated months, e.g. '01,07'. Default: all 12")
parser.add_argument("--output",  default=None,
                    help="Output filename (relative to data/). Auto-generated if omitted")
parser.add_argument("--north",   type=float, default=11.5)
parser.add_argument("--west",    type=float, default=77.0)
parser.add_argument("--south",   type=float, default=7.5)
parser.add_argument("--east",    type=float, default=81.0)
args = parser.parse_args()

AREA   = [args.north, args.west, args.south, args.east]
YEAR   = args.year

if args.months is None:
    MONTHS = [f"{m:02d}" for m in range(1, 13)]
else:
    MONTHS = [m.strip() for m in args.months.split(",")]

os.makedirs(DATA_DIR, exist_ok=True)

# -------------------------------------------------------------------
# 2. Build request based on type
# -------------------------------------------------------------------
if args.type == "monthly":
    DATASET_NAME = "reanalysis-era5-single-levels-monthly-means"
    request = {
        "product_type": "monthly_averaged_reanalysis",
        "variable":     ["10m_u_component_of_wind", "10m_v_component_of_wind"],
        "year":         YEAR,
        "month":        MONTHS,
        "time":         "00:00",
        "area":         AREA,
        "format":       "netcdf",
    }
    suffix = f"_monthly_{YEAR}"

else:  # hourly
    ALL_HOURS = [f"{h:02d}:00" for h in range(0, 24)]
    # Use all 31 days — CDS ignores invalid days per month automatically
    ALL_DAYS = [f"{d:02d}" for d in range(1, 32)]

    DATASET_NAME = "reanalysis-era5-single-levels"
    request = {
        "product_type": "reanalysis",
        "variable":     ["10m_u_component_of_wind", "10m_v_component_of_wind"],
        "year":         YEAR,
        "month":        MONTHS,
        "day":          ALL_DAYS,
        "time":         ALL_HOURS,
        "area":         AREA,
        "format":       "netcdf",
    }
    suffix = f"_hourly_{YEAR}_{''.join(MONTHS)}"

# -------------------------------------------------------------------
# 3. Determine output path
# -------------------------------------------------------------------
if args.output:
    OUTPUT_PATH = os.path.join(DATA_DIR, args.output)
else:
    OUTPUT_PATH = os.path.join(DATA_DIR, f"era5_rameshwaram{suffix}.nc")

# -------------------------------------------------------------------
# 4. Download
# -------------------------------------------------------------------
print(f"Dataset    : {DATASET_NAME}")
print(f"Type       : {args.type}")
print(f"Year       : {YEAR}")
print(f"Months     : {MONTHS}")
print(f"Area (NWS E): {AREA}")
print(f"Saving to  : {OUTPUT_PATH}")

client = cdsapi.Client()
result = client.retrieve(DATASET_NAME, request)
result.download(OUTPUT_PATH)

size_kb = os.path.getsize(OUTPUT_PATH) / 1024
print(f"Download complete. File size: {size_kb:.1f} KiB")
