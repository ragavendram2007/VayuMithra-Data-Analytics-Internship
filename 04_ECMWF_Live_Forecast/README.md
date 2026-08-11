# ECMWF Live Forecast Retrieval

This project isolates the real-time operational weather forecast retrieval pipeline using the European Centre for Medium-Range Weather Forecasts (ECMWF) Open Data API.

## Project Details

### Visual Highlight
#### Retrieved Live 2m Temperature Forecast
![Live Forecast Output](outputs/ecmwf_live_rameshwaram.png)

---

## What is ECMWF Live Forecast?

Unlike **ERA5**, which is a **historical climate reanalysis** dataset representing past weather observations merged with models, the **ECMWF Live Forecast** provides **real-time prognostic predictions** for the upcoming days. 

This script demonstrates how to retrieve operational forecast streams for specific geographical coordinate bounding boxes.

### Stream Configurations
- **Source**: `ecmwf`
- **Stream**: `oper` (Operational)
- **Type**: `fc` (Forecast)
- **Param**: `2t` (2-metre Temperature)
- **Step**: `24` hours ahead
- **Target Coordinates (Rameshwaram)**:
  - North: 9.6° N
  - South: 9.0° N
  - West: 79.1° E
  - East: 79.6° E

## How to Run

### Install ECMWF Client
```bash
pip install ecmwf-opendata
```

### Run Retrieval Script
To retrieve the latest forecast GRIB2 file:
```bash
python scripts/download_live_forecast.py
```
This saves the output file as `ecmwf_live_rameshwaram.grib2` under the global project's data folder (ignored by Git).
