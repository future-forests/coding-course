# Class 5a — geospatial data (netCDF & xarray), solutions.
# Same analysis as the 05a notebook, as a .py file with # %% cells.
# Figures go to JPG with plt.savefig instead of plt.show().

# %%
from pathlib import Path

import matplotlib.pyplot as plt
import xarray as xr

# %%
# Paths built from this script's location, so it runs from any folder
ScriptDir = Path(__file__).resolve().parent   # folder that contains this script
RootDir = ScriptDir.parent                    # one folder up: coding-course/
DataDir = RootDir / 'processed_data'
DataPath = DataDir / 'pred_temperature_C_2024_01_wgs84.nc'
MaskPath = DataDir / 'freiburg_city_mask.nc'
ElevPath = DataDir / 'elevation_m_wgs84.nc'
FigDir = ScriptDir / 'figures'                # figures land next to the script
FigDir.mkdir(exist_ok=True)                   # create the folder if needed

# %%
# 1. Open the netCDF
TempDs = xr.open_dataset(filename_or_obj=DataPath, chunks='auto') # chunks='auto' is to optimize how to better manage memory
print(type(TempDs))
print(TempDs)

# %%
# 2. Select the variable
Temp = TempDs['pred_temperature_C']
print(type(Temp))
print(Temp.dims)

# %%
# 3. Select by position (.isel)
FirstMap = Temp.isel(time=0)
print(FirstMap.dims)

# %%
# plt.pcolormesh(lon, lat, value)
plt.pcolormesh(FirstMap.lon, FirstMap.lat, FirstMap, cmap='coolwarm')

plt.colorbar(label='Temperature (°C)')
plt.title('Predicted 2 m temperature at t=0')
plt.xlabel('Longitude')
plt.ylabel('Latitude')

plt.tight_layout()
plt.savefig(FigDir / 'map_t0.jpg')
plt.close()
print('Saved', FigDir / 'map_t0.jpg')

# %%
# 4. Select by label (.sel)
NoonMap = Temp.sel(time='2024-01-15T12:00')
print(NoonMap.dims)

# %%
plt.pcolormesh(NoonMap.lon, NoonMap.lat, NoonMap, cmap='coolwarm')

plt.colorbar(label='Temperature (°C)')
plt.title('Predicted 2 m temperature at noon')
plt.xlabel('Longitude')
plt.ylabel('Latitude')

plt.tight_layout()
plt.savefig(FigDir / 'map_noon.jpg')
plt.close()
print('Saved', FigDir / 'map_noon.jpg')

# %%
HartheimSeries = Temp.sel(lon=7.6, lat=47.93, method='nearest')
print(HartheimSeries.dims)

# %%
plt.plot(HartheimSeries.time, HartheimSeries) # the x variable can be retrieved with .time

plt.ylabel('Temperature (°C)')
plt.title('Hartheim, hourly predicted temperature, January 2024')
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig(FigDir / 'hartheim_series.jpg')
plt.close()
print('Saved', FigDir / 'hartheim_series.jpg')

# %%
HartheimNoon = Temp.sel(lon=7.6, lat=47.93, time='2024-01-18T21:00', method='nearest')
print(HartheimNoon.values)

# %%
# 5. Slicing
print("before:", Temp.sizes)
FreiburgBox = Temp.sel(lon=slice(7.5, 8.1), lat=slice(48.15, 47.75))
print("after:", FreiburgBox.sizes)

# %%
BoxMap = FreiburgBox.isel(time=0)

plt.pcolormesh(BoxMap.lon, BoxMap.lat, BoxMap, cmap='coolwarm')
plt.colorbar(label='Temperature (°C)')
plt.title('Freiburg–Hartheim box, one timestep')
plt.xlabel('Longitude')
plt.ylabel('Latitude')

plt.tight_layout()
plt.savefig(FigDir / 'box_map.jpg')
plt.close()
print('Saved', FigDir / 'box_map.jpg')

# %%
print("before:", Temp.sizes)
FirstWeek = Temp.sel(time=slice('2024-01-01', '2024-01-07'))
print("after:", FirstWeek.sizes)

# %%
KarlsruheBox = Temp.sel(
    lon=slice(8.2, 8.6),
    lat=slice(49.15, 48.85),
    time=slice('2024-01-08', '2024-01-14'),
)
print(KarlsruheBox.sizes)

# %%
# 6. Reduction
JanMeanMap = Temp.mean('time')
print(JanMeanMap.dims)

# %%
plt.pcolormesh(JanMeanMap.lon, JanMeanMap.lat, JanMeanMap, cmap='coolwarm')
plt.colorbar(label='Temperature (°C)')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.tight_layout()
plt.savefig(FigDir / 'jan_mean_map.jpg')
plt.close()
print('Saved', FigDir / 'jan_mean_map.jpg')

# %%
BoxSpatialMean = FreiburgBox.mean(('lat', 'lon'))
print(BoxSpatialMean.dims)

# %%
plt.plot(BoxSpatialMean.time, BoxSpatialMean)
plt.ylabel('Temperature (°C)')
plt.title('Freiburg–Hartheim box, spatial mean')
plt.tight_layout()
plt.savefig(FigDir / 'box_spatial_mean.jpg')
plt.close()
print('Saved', FigDir / 'box_spatial_mean.jpg')

# %%
BoxLatitudinalMean = FreiburgBox.mean(('lon', 'time'))
print(BoxLatitudinalMean.dims)

plt.plot(BoxLatitudinalMean, BoxLatitudinalMean.lat)
plt.ylabel('Latitude')
plt.xlabel('Temperature (°C)')
plt.title('Freiburg–Hartheim box, latitudinal mean')
plt.tight_layout()
plt.savefig(FigDir / 'box_latitudinal_mean.jpg')
plt.close()
print('Saved', FigDir / 'box_latitudinal_mean.jpg')

# %%
# 7. Changing time resolution (resample)
BoxSeries = FreiburgBox.mean(('lat', 'lon'))

Daily = BoxSeries.resample(time='1D').mean()

plt.plot(Daily.time, Daily, marker='o')
plt.ylabel('Temperature (°C)')
plt.title('Freiburg–Hartheim box, daily mean temperature, January 2024')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(FigDir / 'box_daily_mean.jpg')
plt.close()
print('Saved', FigDir / 'box_daily_mean.jpg')

# %%
# 8. Filtering / masking with .where
# I only want temperature above 5 °C
WarmCells = Temp.where(Temp > 5)

WarmMap = WarmCells.sel(time='2024-01-18T12:00') # example timestep
plt.pcolormesh(WarmMap.lon, WarmMap.lat, WarmMap, cmap='YlOrRd')
plt.colorbar(label='Temperature (°C)')
plt.title('Cells warmer than 5 °C (example timestep)')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.tight_layout()
plt.savefig(FigDir / 'warm_cells.jpg')
plt.close()
print('Saved', FigDir / 'warm_cells.jpg')

# %%
CollectWoodDate = Temp.sel(lon=slice(7.5, 8.1), lat=slice(48.15, 47.75)).sel(time='2024-01-20T14:00', method='nearest')
BelowZero = CollectWoodDate.where(CollectWoodDate < 0)

plt.pcolormesh(BelowZero.lon, BelowZero.lat, BelowZero, cmap='Blues_r')
plt.colorbar(label='Temperature (°C)')
plt.title('20 Jan 14:00, cells below 0 °C')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.tight_layout()
plt.savefig(FigDir / 'frozen_cells.jpg')
plt.close()
print('Saved', FigDir / 'frozen_cells.jpg')

# %%
# 9. Geographic masks
InFreiburg = xr.open_dataarray(MaskPath)

# %%
TempMasked = Temp.where(InFreiburg)

# Select one time-step and zoom
CityMap = TempMasked.sel(time='2024-01-18T12:00', lon=slice(7.65, 7.95), lat=slice(48.1, 47.85))

# Plot
plt.pcolormesh(CityMap.lon, CityMap.lat, CityMap, cmap='coolwarm')
plt.colorbar(label='Temperature (°C)')
plt.title('Predicted temperature inside Freiburg city at noon')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.tight_layout()
plt.savefig(FigDir / 'freiburg_city_map.jpg')
plt.close()
print('Saved', FigDir / 'freiburg_city_map.jpg')

# %%
# 10. City vs countryside
# Mask city
CityOnly = Temp.where(InFreiburg)
CitySeries = CityOnly.mean(('lat', 'lon'))

# Mask rural
RuralOnly = Temp.where(InFreiburg == False)
RuralSeries = RuralOnly.mean(('lat', 'lon'))

# Resample to daily values
CityDaily = CitySeries.resample(time='1D').mean()
RuralDaily = RuralSeries.resample(time='1D').mean()

# Plot
plt.plot(CityDaily.time, CityDaily, label='Inside Freiburg')
plt.plot(RuralDaily.time, RuralDaily, label='Outside Freiburg')
plt.ylabel('Temperature (°C)')
plt.title('Daily mean temperature, January 2024')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig(FigDir / 'city_vs_rural_daily.jpg')
plt.close()
print('Saved', FigDir / 'city_vs_rural_daily.jpg')

# %%
# Difference
DiffSeries = CitySeries - RuralSeries

# Plot
plt.plot(DiffSeries.time, DiffSeries)
plt.axhline(y=0, color='grey', linestyle='--')
plt.ylabel('City − countryside (°C)')
plt.title('Urban heat island intensity, hourly')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(FigDir / 'city_minus_rural_hourly.jpg')
plt.close()
print('Saved', FigDir / 'city_minus_rural_hourly.jpg')

# %%
# 11. Valleys vs ridges
# Open data
Elev = xr.open_dataarray(ElevPath)

# Freiburg zoom
ElevBox = Elev.sel(lon=slice(7.6, 8.1), lat=slice(48.15, 47.75))

# Plot data
plt.pcolormesh(ElevBox.lon, ElevBox.lat, ElevBox, cmap='Greys_r')
plt.colorbar(label='Elevation (m)')
plt.title('Elevation around Freiburg')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.tight_layout()
plt.savefig(FigDir / 'elevation.jpg')
plt.close()
print('Saved', FigDir / 'elevation.jpg')

# %%
# Make mask
ValleyMask = ElevBox < 600
RidgesMask = ElevBox > 900
ValleyMap = ElevBox.where(ValleyMask)
RidgesMap = ElevBox.where(RidgesMask)

# Plot
plt.pcolormesh(ValleyMap.lon, ValleyMap.lat, ValleyMap, cmap='Blues')
plt.pcolormesh(RidgesMap.lon, RidgesMap.lat, RidgesMap, cmap='Reds')
plt.title('Valleys (< 600 m, blue) and ridges (> 900 m, red)')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.tight_layout()
plt.savefig(FigDir / 'valley_ridge_masks.jpg')
plt.close()
print('Saved', FigDir / 'valley_ridge_masks.jpg')

# %%
# Zoom on Freiburg
TempBox = Temp.sel(lon=slice(7.6, 8.1), lat=slice(48.15, 47.75))

#  Masks
ValleyTemp = TempBox.where(ValleyMask)
RidgesTemp = TempBox.where(RidgesMask)

# Make time-series
ValleySeries = ValleyTemp.mean(('lat', 'lon'))
RidgesSeries = RidgesTemp.mean(('lat', 'lon'))

# Resample to daily means
ValleyDaily = ValleySeries.resample(time='1D').mean()
RidgesDaily = RidgesSeries.resample(time='1D').mean()

# Plot
plt.plot(ValleyDaily.time, ValleyDaily, label='Valley (< 600 m)')
plt.plot(RidgesDaily.time, RidgesDaily, label='Ridges (> 900 m)')
plt.ylabel('Temperature (°C)')
plt.title('Daily mean temperature — valley vs ridges, January 2024')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig(FigDir / 'valley_vs_ridges_daily.jpg')
plt.close()
print('Saved', FigDir / 'valley_vs_ridges_daily.jpg')

# %%
DiffSeries = RidgesSeries - ValleySeries

plt.plot(DiffSeries.time, DiffSeries)
plt.axhline(y=0, color='grey', linestyle='--')
plt.ylabel('Ridges − valley (°C)')
plt.title('Temperature inversion signal (positive = warmer on ridges)')
plt.tight_layout()
plt.savefig(FigDir / 'ridges_minus_valley_hourly.jpg')
plt.close()
print('Saved', FigDir / 'ridges_minus_valley_hourly.jpg')
