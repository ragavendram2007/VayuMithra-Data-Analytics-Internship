# WindScope: Spatio-Temporal Wind Resource Analytics using ERA5

## Project Overview
WindScope is an analytical study of the spatial and temporal wind speed and direction variations around Rameshwaram, India, utilizing historical climate reanalysis datasets from the Copernicus Climate Data Store (CDS). It evaluates Rameshwaram's wind resource potential across different timescales (diurnal, monthly, and interannual).

### Visual Highlights
#### Rameshwaram Diurnal Wind Profile (2013)
![Rameshwaram Diurnal Wind](outputs/rameshwaram_2013_diurnal.png)

#### Interannual Wind Velocity Comparison (2012 vs 2014)
![Interannual Comparison](outputs/rameshwaram_2012_vs_2014.png)

#### Spatial Climatology Maps (2012 Monthly Averages)
![Spatial Climatology Maps](outputs/rameshwaram_2012_monthly_maps.png)

---

## 1. Study Domain & Coordinates
The analytical domain centers around the coastal city of Rameshwaram, Tamil Nadu, India, using a spatial bounding box:
- **North**: 11.5° N
- **South**: 7.5° N
- **West**: 77.0° E
- **East**: 81.0° E

This grid captures the Palk Strait and Gulf of Mannar, which are prominent high-wind regions in Southern India.

## 2. Dataset Specs
- **Data Source**: Copernicus Climate Data Store (CDS) / ERA5 Reanalysis
- **Dataset**: `reanalysis-era5-single-levels-monthly-means` (Monthly) and `reanalysis-era5-single-levels` (Hourly)
- **Variables Downloaded**:
  - `10m_u_component_of_wind` ($u_{10}$, East-West velocity component in $m/s$)
  - `10m_v_component_of_wind` ($v_{10}$, North-South velocity component in $m/s$)

## 3. Wind Vector Calculations
The raw downloaded variables represent orthogonal wind vector components. The magnitude (speed) and direction are derived as follows:

### Wind Speed ($m/s$):
$$WS = \sqrt{u_{10}^2 + v_{10}^2}$$

### Wind Direction (degrees, meteorological standard):
$$WD = \left(270 - \frac{180}{\pi} \cdot \operatorname{atan2}(v_{10}, u_{10})\right) \bmod 360$$

## 4. Key Findings
* **Strong Diurnal Cycle**: Wind speeds peak during night/early morning hours (10-11 $m/s$) and dip during the day (6-7 $m/s$).
* **Monsoonal Seasonality**: Wind speeds are highest during the Southwest monsoon months (June-September), peaking in July, and reach their lowest during the transition periods (April and October).
* **Interannual Consistency**: Comparing 2012 and 2014 monthly mean wind velocities shows high year-to-year correlation, validating the predictability of the wind resource.

## 5. How to Run

### Setup API Credentials
Before downloading data from the Copernicus CDS API, you must configure your `.cdsapirc` file.
1. Create a file named `.cdsapirc` in your home folder (e.g., `C:\Users\<username>\.cdsapirc` or `~/.cdsapirc`).
2. Add your CDS url and API key (available from the [CDS registration page](https://cds-beta.climate.copernicus.eu/)):
```text
url: https://cds-beta.climate.copernicus.eu/api
key: <YOUR_API_KEY_HERE>
```

### Dependency Installation
Install dependencies:
```bash
pip install -r requirements.txt
```

### Data Acquisition
To download the historical ERA5 datasets, run:
```bash
# Download 2012 monthly means
python scripts/download_era5.py --year 2012 --type monthly

# Download hourly reanalysis data for January and July 2013
python scripts/download_era5.py --year 2013 --type hourly --months 01,07
```

### Running the Notebooks
Launch the Jupyter environment to explore the analytics pipeline:
```bash
jupyter notebook notebooks/rameshwaram_era5_2012.ipynb
```
