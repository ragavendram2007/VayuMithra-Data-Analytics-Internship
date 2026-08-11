# VayuMithra Data Analytics Internship

This repository documents my technical work completed during my Data Analytics Internship at VayuMithra, with a focus on renewable-energy data, weather and wind analytics, exploratory data analysis, SCADA data, forecasting concepts, and statistical evaluation.

---

## Internship Overview
- **Host Organization**: VayuMithra
- **Domain**: Renewable Energy & Climate Data Analytics
- **Summary of Work**: This portfolio organizes multiple bodies of work covering ERA5 spatial/temporal wind reanalysis, SCADA sensor quality auditing, GFS/LDAPS weather predictions, ARIMA/LSTM time-series forecasting, and statistical testing (ANOVA, Diebold-Mariano).

---

## Projects Directory

| Section | Title | Primary Technologies | Key Deliverables |
|---|---|---|---|
| **01** | [WindScope: ERA5 Wind Analytics](01_WindScope_ERA5/) | Python, CDSAPI, NetCDF, Xarray, Cartopy | Rameshwaram Wind Climatology, Diurnal Profiles |
| **02** | [Korea Wind Power Prediction EDA](02_Korea_Wind_Power_EDA/) | Pandas, Seaborn, SCADA cleaning | Data Quality Report, Weather Correlations |
| **03** | [Forecasting & Model Evaluation](03_Forecasting_And_Model_Evaluation/) | Statsmodels, Keras, TensorFlow, SciPy | ARIMA, LSTM, Diebold-Mariano & ANOVA Tests |
| **04** | [ECMWF Live Forecast Retrieval](04_ECMWF_Live_Forecast/) | ecmwf-opendata, GRIB2 parsing | Live Forecast Bounding Box Downloader |
| **05** | [Internship Reports & Documentation](05_Internship_Reports/) | PowerPoint, Word Documents | Final Presentation Deck, Project Docs |

---

## Technical Skills Demonstrated

- **Programming & Libraries**: Python, Pandas, NumPy, Xarray, NetCDF4, SciPy, Statsmodels, Keras, TensorFlow, CDSAPI, Seaborn, Matplotlib
- **Data Engineering**: Spatial Grid Coordinates Filtering, Vector Algebra (Wind Speed/Direction extraction), SCADA Outlier Handling, Time-Series Resampling
- **Methodologies**: Climate Reanalysis (ERA5), NWP Models (GFS, LDAPS), Time-Series Models (ARIMA, SARIMA, LSTM), Statistical Hypothesis Testing (ANOVA, Diebold–Mariano)

---

## Visual Showcase

### Rameshwaram Diurnal Wind Profile
![Rameshwaram Diurnal Wind Profile](01_WindScope_ERA5/outputs/rameshwaram_2013_diurnal.png)

### Korea SCADA Data Outlier Analysis
![SCADA Outliers](02_Korea_Wind_Power_EDA/outputs/10_scada_outliers.png)

### GFS & LDAPS Weather Heatmap Correlation
![Correlation Heatmap](02_Korea_Wind_Power_EDA/outputs/07_correlation_heatmap.png)

---

## Repository Tree

```text
VayuMithra-Data-Analytics-Internship/
│
├── README.md               # Main internship portfolio overview
├── requirements.txt         # Root Python requirements
├── .gitignore              # Ignores large NetCDF, GRIB, and CSV files
│
├── 01_WindScope_ERA5/      # Project 1: WindScope ERA5 Analytics
│   ├── README.md
│   ├── notebooks/
│   │   └── rameshwaram_era5_2012.ipynb
│   ├── scripts/
│   │   └── download_era5.py
│   └── outputs/            # Rameshwaram figures
│
├── 02_Korea_Wind_Power_EDA/ # Project 2: Korea Wind Prediction EDA
│   ├── README.md           # Converted Comprehensive EDA Report
│   ├── data/
│   │   └── README.md       # Dataset instructions
│   └── outputs/            # 10 EDA plots
│
├── 03_Forecasting_And_Model_Evaluation/ # Project 3: ARIMA vs LSTM
│   ├── README.md
│   └── notebooks/
│       ├── arima_vs_lstm_forecasting.ipynb
│       └── dual_arima_pipeline.ipynb
│
├── 04_ECMWF_Live_Forecast/  # Project 4: Live forecast downloader
│   ├── README.md
│   ├── scripts/
│   │   └── download_live_forecast.py
│   └── outputs/
│
├── 05_Internship_Reports/   # Project 5: Reports and Slide Decks
│   ├── README.md
│   └── reports/
│       ├── VayuMithra_Internship_Presentation.pptx
│       ├── Vayumithra_DM_Test_Forecasting_Report_Revised.docx
│       └── Rameshwaram_ERA5_Project_Documentation.docx
│
└── docs/                   # Supporting documentation
    ├── internship_overview.md
    └── learning_outcomes.md
```

---

## Reproducibility & Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/<your-username>/VayuMithra-Data-Analytics-Internship.git
   cd VayuMithra-Data-Analytics-Internship
   ```

2. **Install requirements**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Explore Notebooks**:
   Run Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

---

## Data Availability & Privacy
Large NetCDF files (`.nc`), raw weather forecasting CSVs, and SCADA databases are excluded from this repository via `.gitignore` to keep the codebase lightweight and comply with data distribution terms. Setup scripts and README guides are provided in the respective project directories to show how to retrieve or set up the datasets.
