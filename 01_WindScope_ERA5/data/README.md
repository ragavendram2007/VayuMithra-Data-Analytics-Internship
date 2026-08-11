# WindScope Datasets

Due to file size and distribution guidelines, NetCDF (`.nc`) files are excluded from the repository via `.gitignore`. The scripts will download them directly to this directory.

## Expected Files

- `era5_rameshwaram_monthly_2012.nc` (~53 KB) - Contains monthly mean wind components for 2012.
- `era5_rameshwaram_monthly_2014.nc` (~53 KB) - Contains monthly mean wind components for 2014.
- `era5_rameshwaram_hourly_2013_0107.nc` (~2.2 MB) - Contains hourly wind components for January and July 2013.
- `rameshwaram_2012_monthly_stats.csv` (~1 KB) - Derived monthly wind statistics (speed, direction, variance).

## CDS API Key Required
Make sure to obtain your API key from the Copernicus Climate Data Store and save it to `~/.cdsapirc`. Once configured, run `scripts/download_era5.py` to retrieve these datasets.
