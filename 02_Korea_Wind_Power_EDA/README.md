# Korea Wind Power Prediction — Comprehensive Exploratory Data Analysis (EDA)

This folder contains a detailed Exploratory Data Analysis (EDA) of the Korea Wind Power Prediction dataset, covering turbine specs, SCADA metrics, GFS & LDAPS weather forecasts, and power generation profiles.

## 1. DATASET OVERVIEW

Competition Goal: Predict hourly wind power generation (kWh) for 3 KPX groups
for the entire year of 2025.

Training Period: 2022-01-01 01:00 to 2025-01-01 00:00 (3 years)
Test Period:    2025-01-01 01:00 to 2026-01-01 00:00 (1 year to predict)
Time Zone: KST (UTC+9), YYYY-MM-DD HH:MM:SS format
Encoding: UTF-8 with BOM (utf-8-sig)

File Summary:
  train_labels.csv                  26304 rows,  8 cols - Target: Hourly power for 3 KPX groups
  ldaps_train.csv                  420864 rows, 35 cols - LDAPS weather forecast (16 grids, 1.5km res)
  gfs_train.csv                    236736 rows, 40 cols - GFS weather forecast (9 grids, 0.25 deg res)
  scada_vestas_train.csv           157819 rows, 37 cols - Vestas SCADA (12 turbines, 10-min)
  scada_unison_train.csv           105264 rows, 16 cols - Unison SCADA (5 turbines, 10-min)
  ldaps_test.csv                   140160 rows, 35 cols - LDAPS test data
  gfs_test.csv                      78840 rows, 40 cols - GFS test data
  sample_submission.csv              8760 rows,  5 cols - Submission template
  info.xlsx                            20 rows, 12 cols - Turbine metadata

## 2. TARGET VARIABLE ANALYSIS

![Power Distribution Density](outputs/04_distribution.png)

Columns: kst_dtm (datetime), kpx_group_1 (kWh), kpx_group_2 (kWh), kpx_group_3 (kWh)

### 2.1 Missing Values
kst_dtm           0
kpx_group_1     104
kpx_group_2     103
kpx_group_3    8766
month             0
hour              0
year              0
weekday           0

Key finding: kpx_group_3 has 8766 missing rows - NO data for the entire year 2022.
Data for kpx_group_3 starts from 2023-01-01.

### 2.2 Basic Statistics
       kpx_group_1  kpx_group_2  kpx_group_3
count     26200.00     26201.00     17538.00
mean       6621.98      7076.84      5563.82
std        6582.44      7001.15      6294.58
min           0.00         0.00         0.00
25%         549.60       549.60       159.10
50%        4252.17      4382.34      2719.07
75%       12206.90     13508.59      9979.58
max       21275.30     21362.08     21130.67

### 2.3 Capacity Factors (CF = Actual Power / Rated Capacity x 100%)
  kpx_group_1 (Vestas 21.6 MW)
    Rated Capacity: 21600 kWh (hourly)
    Mean CF: 30.7%
    Median CF: 19.7%
    Max CF: 98.5%
    Std Dev CF: 30.5%
    Zero power readings: 3001 (11.5% of non-null)

  kpx_group_2 (Vestas 21.6 MW)
    Rated Capacity: 21600 kWh (hourly)
    Mean CF: 32.8%
    Median CF: 20.3%
    Max CF: 98.9%
    Std Dev CF: 32.4%
    Zero power readings: 2992 (11.4% of non-null)

  kpx_group_3 (Unison 21.0 MW)
    Rated Capacity: 21000 kWh (hourly)
    Mean CF: 26.5%
    Median CF: 12.9%
    Max CF: 100.6%
    Std Dev CF: 30.0%
    Zero power readings: 2846 (16.2% of non-null)

### 2.4 Cross-Correlation Between KPX Groups
             kpx_group_1  kpx_group_2  kpx_group_3
kpx_group_1       1.0000       0.9553       0.9037
kpx_group_2       0.9553       1.0000       0.9283
kpx_group_3       0.9037       0.9283       1.0000

kpx_group_1 vs kpx_group_2 (both Vestas, same capacity):
  Mean difference: -454.0 kWh
  Std of difference: 2071.4 kWh
  Min difference: -15244.2 kWh
  Max difference: 9791.6 kWh
  Interpretation: Groups 1 and 2 are very similar (r=0.96). Group 3 also
  highly correlated (r=0.90-0.93) despite different turbine manufacturer.

## 3. SEASONAL & TEMPORAL PATTERNS

#### Target Time Series
![Time Series of 3 KPX Groups](outputs/01_timeseries.png)

#### Capacity Factor Analysis
![Capacity Factors Boxplot](outputs/09_capacity_factor.png)

### 3.1 Monthly Patterns

![Monthly Average Trends](outputs/05_monthly_trend.png)
![Monthly Distribution Boxplot](outputs/02_monthly_boxplot.png)
Monthly Average Power (kWh):
      kpx_group_1         kpx_group_2         kpx_group_3        
             mean     std        mean     std        mean     std
month                                                            
1          9355.3  7158.3      9685.1  7380.2      8498.6  6613.2
2          6844.9  7011.0      6980.2  7328.6      4592.9  6257.6
3          7098.6  6353.4      7681.6  6993.5      6601.1  6603.4
4          6908.9  6467.1      7510.1  6948.5      5483.7  5916.1
5          7052.5  6355.2      7259.5  6453.1      5449.6  5813.3
6          4931.3  5532.1      5314.7  5853.7      3594.0  4921.6
7          5637.7  6264.8      6207.9  6665.7      7521.3  7236.1
8          3975.5  4897.0      4757.9  5956.2      2489.5  4261.4
9          3184.1  4297.6      3612.1  4760.0      2046.8  3026.4
10         4831.0  5781.1      5040.2  6189.0      3219.8  4387.7
11         8142.3  7195.1      8170.4  7328.1      7603.1  7375.9
12        11339.5  6404.3     12493.0  6978.8      9481.2  6106.5

Key findings:
  - Highest production: December (11,339 / 12,493 / 9,481 kWh)
  - Lowest production: September (3,184 / 3,612 / 2,047 kWh)
  - Winter (Dec-Feb) produces ~3-4x more than summer (Aug-Sep)
  - Very high within-month variability (std is often close to or exceeds mean)

### 3.2 Hourly Patterns (Diurnal Cycle)

![Hourly Average Trends](outputs/06_hourly_trend.png)
![Hourly Distribution Boxplot](outputs/03_hourly_boxplot.png)
Hourly Average Power (kWh):
      kpx_group_1  kpx_group_2  kpx_group_3
hour                                       
0          7926.5       8536.0       6746.6
1          8036.8       8588.5       6681.9
2          8117.7       8690.5       6594.5
3          8223.3       8763.5       6615.4
4          8284.4       8757.6       6534.9
5          8130.2       8609.1       6341.4
6          7845.8       8343.3       6009.6
7          7612.4       8056.1       5662.6
8          7087.1       7522.1       5416.0
9          6383.6       6868.8       5196.6
10         5627.2       6200.4       4907.5
11         5093.5       5643.8       4613.7
12         4912.7       5393.3       4534.3
13         4869.4       5241.5       4419.1
14         4887.9       5252.9       4427.5
15         4986.1       5290.9       4476.0
16         5068.4       5247.7       4445.0
17         5222.5       5452.6       4620.8
18         5516.6       5789.8       4875.0
19         6060.6       6440.9       5350.2
20         6579.9       7021.5       5729.8
21         7093.2       7661.5       6158.7
22         7518.3       8054.1       6439.7
23         7801.0       8375.3       6725.9

Key findings:
  - Night/morning hours (0-6) produce the most power (~7,900-8,300 kWh G1)
  - Midday hours (12-14) produce the least (~4,900 kWh G1)
  - This is consistent with diurnal wind patterns (stronger winds at night)

### 3.3 Year-over-Year Comparison
      kpx_group_1  kpx_group_2  kpx_group_3
year                                       
2022       6561.3       7520.5          NaN
2023       7000.4       7226.1       5638.9
2024       6302.7       6488.4       5487.7
2025      20870.3      21304.2      16328.9

  - 2023 was slightly higher than 2024 for all groups
  - Note: 2025 value shown is only the first hour (Jan 1 00:00), not meaningful

## 4. LDAPS WEATHER FORECAST DATA

Shape: (420864, 35)
Spatial Resolution: ~1.5 km
Number of Grids: 16 (grid IDs 1 through 16)
Weather Variables: 32
Rows per Forecast Time: 16 (one row per grid)
Total Forecast Times: 26304 (matches train_labels exactly)
Missing Values: 0 (completely clean for training period)

Weather Variables (column names are self-descriptive):
  WIND: heightAboveGround_10_10u, heightAboveGround_10_10v (10m wind)
        heightAboveGround_50_50MUmax, _MUmin, _MVmax, _MVmin (50m wind extremes)
        heightAboveGround_5_XBLWS, _YBLWS (5m boundary layer wind)
  TEMPERATURE: heightAboveGround_2_t (2m temp), _dpt (dew point)
  HUMIDITY: heightAboveGround_2_r (relative), _q (specific)
  PRESSURE: surface_0_sp (surface), meanSea_0_prmsl (sea level)
  RADIATION: surface_0_NDNSW (net shortwave), surface_0_NDNLW (net longwave)
             heightAboveGround_2_SWDIR (direct), _SWDIF (diffuse)
  CLOUDS: etc_0_hcc (high), _mcc (mid), _lcc (low), _VLCDC (very low)
  PRECIP: surface_0_avg_lsprate (rain rate), _lssrate (snow rate), _ncpcp (convective)
  OTHER: etc_0_blh (boundary layer height), surface_0_lsm (land/sea mask),
         surface_0_h (elevation), surface_0_snol (snow), _SNOM (snow melt)

## 5. GFS WEATHER FORECAST DATA

Shape: (236736, 40)
Spatial Resolution: ~0.25 degrees
Number of Grids: 9 (grid IDs 1 through 9)
Weather Variables: 37
Rows per Forecast Time: 9 (one row per grid)
Total Forecast Times: 26304 (matches train_labels exactly)
Missing Values: 0 (completely clean)

Additional GFS variables not in LDAPS:
  - Wind at 80m height (heightAboveGround_80_u, _v)
  - Wind at 100m height (heightAboveGround_100_100u, _100v)
  - Planetary Boundary Layer (planetaryBoundaryLayer_0_u, _v, _VRATE)
  - Surface gust (surface_0_gust)
  - Total cloud cover (atmosphere_0_tcc)
  - Upper air: 850hPa, 700hPa, 500hPa levels (temperature, wind, humidity, geopotential)

## 6. WEATHER FEATURE CORRELATION WITH POWER

![Weather Correlations Heatmap](outputs/07_correlation_heatmap.png)

Method: Averaged weather variables across all grids per forecast time,
then computed Pearson correlation with kpx_group_1.

### 6.1 LDAPS - Top 10 Features Correlated with Power
heightAboveGround_50_50MUmin    0.6854
heightAboveGround_50_50MUmax    0.6809
heightAboveGround_10_10u        0.6796
heightAboveGround_5_XBLWS       0.3794
heightAboveGround_5_YBLWS       0.3154
heightAboveGround_50_50MVmin    0.2957
heightAboveGround_10_10v        0.2720
heightAboveGround_50_50MVmax    0.2700
surface_0_ncpcp                 0.0205
surface_0_avg_lsprate           0.0203

### 6.2 LDAPS - Bottom 10 (Most Negative) Features
etc_0_mcc                   -0.1349
heightAboveGround_2_SWDIR   -0.1520
surface_0_NDNSW             -0.1887
heightAboveGround_2_SWDIF   -0.2031
surface_0_sp                -0.2181
heightAboveGround_2_q       -0.2486
heightAboveGround_2_dpt     -0.3059
heightAboveGround_2_t       -0.3149
surface_0_lsm                   NaN
surface_0_h                     NaN

### 6.3 GFS - Top 10 Features Correlated with Power
isobaricInhPa_850_u               0.6788
heightAboveGround_100_100u        0.6470
heightAboveGround_80_u            0.6450
heightAboveGround_10_10u          0.6425
planetaryBoundaryLayer_0_u        0.5853
surface_0_gust                    0.5687
isobaricInhPa_700_u               0.4831
planetaryBoundaryLayer_0_VRATE    0.3764
isobaricInhPa_500_u               0.3051
heightAboveGround_10_10v          0.2857

### 6.4 GFS - Bottom 10 (Most Negative) Features
surface_0_dswrf           -0.2105
isobaricInhPa_700_t       -0.2352
isobaricInhPa_850_t       -0.2400
heightAboveGround_2_2sh   -0.2509
isobaricInhPa_850_r       -0.2578
isobaricInhPa_500_t       -0.2781
heightAboveGround_2_2d    -0.3028
surface_0_dlwrf           -0.3125
heightAboveGround_2_2t    -0.3156
isobaricInhPa_500_gh      -0.3185

### 6.5 Key Correlation Insights
  STRONGEST PREDICTORS (r > 0.6):
    - U-component (East-West) wind at all heights (10m, 50m, 80m, 100m): r = 0.64-0.69
    - 850hPa U-wind (GFS): r = 0.68
  MODERATE PREDICTORS (r = 0.3-0.6):
    - Surface gust (GFS): r = 0.57
    - PBL U-wind (GFS): r = 0.59
    - 700hPa U-wind (GFS): r = 0.48
    - Boundary layer X/Y wind (LDAPS): r = 0.32-0.38
    - V-component wind (North-South): r = 0.27-0.30
  NEGATIVE CORRELATION:
    - Temperature, humidity, dew point, pressure, radiation all negatively
      correlated. High temperature and high pressure = stable atmosphere = less wind.

## 7. SCADA VESTAS DATA (12 Turbines, 3.6 MW each)

Shape: (157819, 37)
Period: 2022-01-01 01:00:00 to 2025-01-01 00:00:00
Resolution: 10-minute intervals
Unique timestamps: 157819 (close to expected 157,680 for 3 years)
Missing values: 0

### 7.1 CRITICAL DATA QUALITY ISSUE - Extreme Outliers

![SCADA Power Outliers showing Data Corruption](outputs/10_scada_outliers.png)
Power readings should be 0-600 kW (3.6MW / 6 for 10-min) per turbine.
However, the data contains extreme values:
  Max values: up to +/- 51 MILLION (clearly data corruption)
  99th percentile: ~600 kW (reasonable)
  Negative values: 13-24% of readings
Action needed: Clip power to [0, 600] range before use.

  vestas_wtg01_power_kw10m            negatives=24784, zeros=11753, 99th%ile=   601.0, max=  42512957.0
  vestas_wtg02_power_kw10m            negatives=23751, zeros= 8834, 99th%ile=   601.0, max=  41959813.0
  vestas_wtg03_power_kw10m            negatives=21506, zeros= 9291, 99th%ile=   601.0, max=  46559445.0
  vestas_wtg04_power_kw10m            negatives=26723, zeros=11538, 99th%ile=   600.0, max=  40642699.0
  vestas_wtg05_power_kw10m            negatives=27255, zeros=17522, 99th%ile=   600.0, max=  33717814.0
  vestas_wtg06_power_kw10m            negatives=28489, zeros= 8306, 99th%ile=   599.0, max=  34184409.0
  vestas_wtg07_power_kw10m            negatives=37209, zeros= 6008, 99th%ile=   593.0, max=  29770834.0
  vestas_wtg08_power_kw10m            negatives=28198, zeros= 8435, 99th%ile=   599.0, max=  42300996.0
  vestas_wtg09_power_kw10m            negatives=27372, zeros= 8683, 99th%ile=   601.0, max=  43556994.0
  vestas_wtg10_power_kw10m            negatives=20141, zeros= 9180, 99th%ile=   601.0, max=  51376454.0
  vestas_wtg11_power_kw10m            negatives=23658, zeros=10713, 99th%ile=   601.0, max=  51770425.0
  vestas_wtg12_power_kw10m            negatives=28135, zeros= 8042, 99th%ile=   601.0, max=  41447795.0

### 7.2 Wind Speed Statistics
                 min    max  mean   std
vestas_wtg01_ws  0.0  22.80  7.05  3.73
vestas_wtg02_ws  0.0  27.12  7.04  3.86
vestas_wtg03_ws  0.0  27.60  7.29  3.97
vestas_wtg04_ws  0.0  26.34  6.82  3.56
vestas_wtg05_ws  0.0  22.30  6.10  3.46
vestas_wtg06_ws  0.0  23.98  6.40  3.35
vestas_wtg07_ws  0.0  21.59  5.98  3.09
vestas_wtg08_ws  0.0  27.29  6.90  3.78
vestas_wtg09_ws  0.0  26.34  7.15  3.90
vestas_wtg10_ws  0.0  30.75  7.99  4.53
vestas_wtg11_ws  0.0  31.12  8.00  4.63
vestas_wtg12_ws  0.0  27.50  7.20  4.14

  Wind speed range: 0 to 31 m/s (reasonable)
  Mean: 6-8 m/s across turbines
  Wind direction data also available (_wd columns)

## 8. SCADA UNISON DATA (5 Turbines, 4.2 MW each)

![Unison Missing Data Pattern](outputs/08_missing_pattern.png)

Shape: (105264, 16)
Period: 2023-01-01 00:10:00 to 2025-01-01 00:00:00
Note: Unison data starts from Jan 2023 (matches kpx_group_3 availability)
Missing values: 9511 total

Missing Values by Column:
kst_dtm                        0
unison_wtg01_power_kw10m     208
unison_wtg02_power_kw10m    1362
unison_wtg03_power_kw10m     352
unison_wtg04_power_kw10m     150
unison_wtg05_power_kw10m     142
unison_wtg01_ws             1466
unison_wtg02_ws             1424
unison_wtg03_ws              447
unison_wtg04_ws              380
unison_wtg05_ws             1379
unison_wtg01_wd              208
unison_wtg02_wd             1354
unison_wtg03_wd              347
unison_wtg04_wd              152
unison_wtg05_wd              140

Power Statistics (clean - no extreme outliers like Vestas):
       unison_wtg01_power_kw10m  unison_wtg02_power_kw10m  unison_wtg03_power_kw10m  unison_wtg04_power_kw10m  unison_wtg05_power_kw10m
count                 105056.00                 103902.00                 104912.00                 105114.00                 105122.00
mean                     162.75                    145.41                    201.07                    196.39                    221.54
std                      213.97                    209.50                    241.75                    239.22                    262.72
min                        0.00                      0.00                      0.00                      0.00                      0.00
25%                        0.00                      0.00                      0.00                      0.00                      0.00
50%                       67.00                     34.50                    100.00                    100.00                    100.00
75%                      289.00                    200.00                    395.00                    362.75                    416.00
max                      800.00                   1000.00                    900.00                    800.00                    800.00

  Unison power values look reasonable (0-1000 kW range)
  ~1% missing values spread across sensors - needs simple imputation

## 9. TEST DATA

LDAPS Test:
  Shape: (140160, 35)
  Period: 2025-01-01 01:00:00 to 2026-01-01 00:00:00
  Forecast times to predict: 8760
  Missing values: 752 (0.02% of cells)
  Columns with missing values (scattered across specific forecast times):
    heightAboveGround_50_50MUmax: 48 missing
    heightAboveGround_50_50MUmin: 48 missing
    heightAboveGround_50_50MVmax: 48 missing
    heightAboveGround_50_50MVmin: 48 missing
    heightAboveGround_5_YBLWS: 16 missing
    heightAboveGround_2_t: 16 missing
    heightAboveGround_2_dpt: 16 missing
    heightAboveGround_2_r: 16 missing
    heightAboveGround_2_q: 16 missing
    surface_0_sp: 48 missing
    meanSea_0_prmsl: 48 missing
    etc_0_blh: 48 missing
    etc_0_hcc: 48 missing
    etc_0_mcc: 48 missing
    etc_0_lcc: 48 missing
    etc_0_VLCDC: 48 missing
    surface_0_SNOM: 48 missing
    surface_0_lsm: 48 missing
    surface_0_h: 48 missing

GFS Test:
  Shape: (78840, 40)
  Period: 2025-01-01 01:00:00 to 2026-01-01 00:00:00
  Forecast times: 8760
  Missing values: 0 (completely clean)

## 10. TURBINE METADATA (info.xlsx)

Total Turbines: 17

Manufacturer Breakdown:
  VESTAS V126: 12 turbines (3.6 MW each)
  UNISON U136: 5 turbines (4.2 MW each)

KPX Group Allocation:
  KPX Group 1: Vestas WT01 through WT08 (8 x 3.6 = 21.6 MW)
  KPX Group 2: Vestas WT09 through WT12 (4 x 3.6 = 21.6 MW - only 4 turbines)
  KPX Group 3: Unison WT01 through WT05 (5 x 4.2 = 21.0 MW)

Turbine Specifications:
  Hub Height: 117m (all turbines)
  Rotor Diameter: 126m (Vestas), 136m (Unison)
  Location: Taebaek wind farm, South Korea
  Coordinates: ~37deg 16-17min N, 128deg 57-58min E

## 11. SUBMISSION FORMAT

Shape: (8760, 5)
Columns: ['forecast_id', 'forecast_kst_dtm', 'kpx_group_1', 'kpx_group_2', 'kpx_group_3']
Prediction Period: 2025-01-01 01:00:00 to 2026-01-01 00:00:00
Total Predictions: 8760 (8760 hours = 365 days x 24 hours)
Task: Fill kpx_group_1, kpx_group_2, kpx_group_3 columns with predicted kWh values
Note: forecast_id and forecast_kst_dtm must NOT be changed

## 12. KEY FINDINGS & INSIGHTS SUMMARY

A) TARGET VARIABLE
   - kpx_group_1 & kpx_group_2 (both Vestas) are nearly identical (corr = 0.96)
   - kpx_group_3 (Unison) missing entire year 2022 - only 2 years available
   - Mean capacity factors: 30.7% (G1), 32.8% (G2), 26.5% (G3)
   - 11-16% of readings are ZERO (turbines stationary due to no wind)
   - Never exceeds 100% of rated capacity (max CF ~99%)

B) SEASONALITY
   - Winter (Dec-Jan): 3-4x more power than summer (Aug-Sep)
   - Night hours produce more than daytime (diurnal wind cycle)
   - High variability - std often exceeds or equals mean
   - Include month and hour as features in the model

C) BEST WEATHER PREDICTORS
   - U-component (East-West) wind at multiple heights: r = 0.64 - 0.69
   - Surface gust (GFS): r = 0.57
   - Vertical wind in boundary layer (GFS): r = 0.38
   - Temperature, humidity, pressure all negatively correlated
   - Both LDAPS (higher spatial res) and GFS (more upper-air vars) are valuable

D) SCADA DATA
   - Vestas: SEVERE outliers (+/- 50M) - must clip to [0, 600] before use
   - Vestas: 10-min data needs resampling to hourly to match target
   - Unison: minor missing (~1%) but no extreme outliers
   - SCADA can be aggregated per group to create additional features

E) DATA QUALITY
   - LDAPS train: completely clean. LDAPS test: 0.02% missing
   - GFS train & test: completely clean (no missing values)
   - All CSV files use UTF-8 with BOM encoding

F) MODELING RECOMMENDATIONS
   - Primary features: U-component wind at 10m/50m (LDAPS) + 80m/100m/850hPa (GFS)
   - Include month, hour as cyclic features
   - Handle kpx_group_3 separately (train on 2023-2024 only, or use transfer learning)
   - SCADA features after cleaning: aggregate turbine power per group
   - Consider zero-inflated models (Tweedie regression, zero-inflated Gamma)
   - Target is bounded [0, capacity] - consider log-transform or beta regression

================================================================================
