# Learning Outcomes

The VayuMithra Data Analytics Internship provided deep practical exposure to atmospheric data processing, predictive modeling, statistical validation, and portfolio-grade documentation.

## Skills Acquired

### 1. Meteorological Data Processing
- **Format Handling**: Learned to work with climate and forecast files like **NetCDF (`.nc`)** and **GRIB2 (`.grib2`)** using packages like `xarray` and `netCDF4`.
- **Wind Vector Mathematics**: Converted raw orthogonal $u$ and $v$ wind velocities into meteorological wind speeds and compass wind directions.

### 2. Exploratory Data Analysis & SCADA Cleaning
- **Data Quality Assessment**: Handled extreme data outliers and corruption issues in turbine SCADA datasets (clipping non-physical values up to 50M down to physical ranges of 0-600 kW).
- **Temporal Alignment**: Resampled high-frequency (10-minute) sensor streams to hourly frequencies to align with forecast models.
- **Correlation Mapping**: Computed Pearson coefficients between global GFS/local LDAPS variables (e.g. boundary layer wind components) and real power outputs.

### 3. Forecasting & Statistical Validation
- **Model Comparative Studies**: Implemented classic ARIMA/SARIMA pipelines and deep learning LSTM networks.
- **Hypothesis Testing**: Applied statistical tests like the **Diebold–Mariano** test for relative predictive accuracy and **ANOVA** to validate forecast errors.
