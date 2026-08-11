# Dataset Specifications — Korea Wind Power Prediction

Due to size limitations (e.g. `ldaps_train.csv` is 26.7 MB) and licensing restrictions, the raw competition dataset files are excluded from this Git repository. This README describes how to obtain the files and the expected directory structure to replicate the analysis.

## Expected Directory Layout

Place all files inside `02_Korea_Wind_Power_EDA/data/` or configure paths accordingly:

```text
02_Korea_Wind_Power_EDA/data/
├── train/
│   ├── train_labels.csv          # Hourly actual power generation (3 groups)
│   ├── ldaps_train.csv           # LDAPS weather forecast (training period)
│   ├── gfs_train.csv             # GFS weather forecast (training period)
│   ├── scada_vestas_train.csv    # SCADA logs for Vestas turbines
│   └── scada_unison_train.csv    # SCADA logs for Unison turbines
│
├── test/
│   ├── ldaps_test.csv            # LDAPS weather forecast (test period)
│   └── gfs_test.csv              # GFS weather forecast (test period)
│
├── sample_submission.csv         # Submission template (8,760 hours of 2025)
└── info.xlsx                     # Turbine location and specifications metadata
```

## Dataset File Summary

| File Name | Rows | Columns | Description |
|---|---|---|---|
| `train_labels.csv` | 26,304 | 8 | Target: Hourly power output for KPX Groups 1, 2, and 3 |
| `ldaps_train.csv` | 420,864 | 35 | Local forecast (LDAPS, ~1.5km grid, 16 grids) |
| `gfs_train.csv` | 236,736 | 40 | Global forecast (GFS, ~0.25 deg grid, 9 grids) |
| `scada_vestas_train.csv` | 157,819 | 37 | 10-min SCADA logs for 12 Vestas V126 turbines (3.6 MW each) |
| `scada_unison_train.csv` | 105,264 | 16 | 10-min SCADA logs for 5 Unison U136 turbines (4.2 MW each) |
| `ldaps_test.csv` | 140,160 | 35 | Test features (LDAPS, 2025 forecasting year) |
| `gfs_test.csv` | 78,840 | 40 | Test features (GFS, 2025 forecasting year) |
| `info.xlsx` | 20 | 12 | Coordinates, hub heights, rotor diameters, and group allocations |
