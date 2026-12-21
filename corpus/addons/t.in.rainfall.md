# t.in.rainfall

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.in.rainfall`
> **Language**: make, python. Entry point: `t.in.rainfall.py`.
> **Status**: local source; not necessarily published online.

Downloads rainfall (GPM IMERG, ERA5, TerraClimate) from the Microsoft Planetary Computer and imports it as space-time raster datasets.

## Interface (from parser directives / C definitions)

Flags:

- `-e` Estimate the download for the request, then exit
- `-l` List the sources, their grids, periods and chunk layout, then exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| source | string | no |  | imerg | Rainfall dataset to read |
| start | string | no |  |  | First day, YYYY-MM-DD, or first month, YYYY-MM (UTC) |
| end | string | no |  |  | Last day, YYYY-MM-DD, or last month, YYYY-MM (UTC), inclusive |
| step | string | no |  | monthly | Time step of the output maps |
| statistics | string | no | yes | total | Monthly statistics, one STRDS each (statistics other than total need step=monthly and a sub-daily source) |
| wet_threshold | double | no |  | 1.0 | Daily total in mm from which a day counts as wet |
| north,west,south,east | double | no | yes |  | Bounding box in WGS84 degrees (default the current region, plus one grid cell) |
| output_prefix | string | no |  | rain | Prefix of the output STRDS names, <output_prefix>_<source>[_<statistic>] |
| resample | string | no |  | nearest | Resampling method used by r.import when the project is not in WGS84 |
| cache_dir |  | no |  |  | Directory to keep the window of every chunk read, reused by later runs and after an interruption (default a temporary directory) |
| max_transfer | double | no |  | 2000 | Largest estimated download in MB that the module starts without failing (0 = no limit) |
| rate | integer | no |  | 0 | Download rate limit in kB/s (0 = no limit) |

## Source map

- `t.in.rainfall.py`: `within_coverage@180`, `cleanup@203`, `_product@428`, `lon_window@439`, `lat_window@456`, `geotransform@468`, `parse_day@472`, `month_start@486`, `next_month@490`, `months@494`, `imerg_blocks@510`, `era5_blocks@529`, `terraclimate_blocks@564`, `day_of@655`, `daily@659`, `monthly@681`, `write_tif@715`, `map_name@737`, `default_area@829`, `list_sources@838`, `estimate@852`, `main@868`
- `tests/conftest.py`: `rainfall@31`
- `tests/rainfall_test.py`: `test_parse_day@13`, `test_months@20`, `test_lon_window_plain_and_wrapped@29`, `test_lat_window_north_first@44`, `test_plan_groups_by_chunk@59`, `test_within_coverage@73`, `test_imerg_blocks@85`, `test_terraclimate_blocks@97`, `rainfall_days@111`, `test_era5_blocks_cross_store@117`, `test_era5_last_day_dropped@131`, `test_daily_keeps_only_complete_days@138`, `test_monthly_statistics@149`, `test_terraclimate_window_live@171`, `test_era5_day_live@182`

## Documentation found in the project

<!-- source: t.in.rainfall.html -->

## DESCRIPTION

*t.in.rainfall* downloads rainfall from the [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com) for an area and a period, aggregates it to the chosen time step and imports it as space-time raster datasets (STRDS). No account is needed: the module asks the Planetary Computer for a short-lived access token for each collection.

Three sources are available, chosen with **source**:

| Source       | Collection    | Variable                                  | Grid                     | Native step | Period on the Planetary Computer |
|--------------|---------------|-------------------------------------------|--------------------------|-------------|----------------------------------|
| imerg        | gpm-imerg-hhr | precipitationCal (GPM IMERG Final, V06)   | 0.1 degree               | half-hour   | 2000-06-01 to 2021-05-31         |
| era5         | era5-pds      | total precipitation (1-hour accumulation) | 0.25 degree              | hour        | 1979-01-01 to 2020-12-31         |
| terraclimate | terraclimate  | ppt                                       | 1/24 degree (about 4 km) | month       | 1958-01 to 2021-12               |

The Planetary Computer copies end where the table says, even where the datasets themselves continue at their producers (NASA GES DISC for IMERG, the Copernicus Climate Data Store for ERA5, the University of Idaho for TerraClimate). Use **-l** to print the table.

### Time steps and statistics

**step** sets the time step of the output maps:

- **native**: the dataset's own step, in mm per step (IMERG gives 1 440 maps a month).
- **daily**: UTC days, the sum of the native steps. Only for imerg and era5.
- **monthly** (default): calendar months; the period is extended to whole months.

For a sub-daily source and **step=monthly**, **statistics** adds monthly statistics computed from the UTC daily totals, each in its own STRDS:

- **total**: the monthly total (mm), STRDS
  \_
  ;
- **wettest_day**: the largest daily total of the month (mm), STRDS
  \_
  \_wettest_day;
- **wet_days**: the number of days at or above **wet_threshold** mm, STRDS
  \_
  \_wet_days.

Maps are named *\_YYYYMM* (monthly), *\_YYYYMMDD* (daily) or *\_YYYYMMDDHHMM* (native sub-daily), and are registered with their time interval (start included, end excluded, UTC).

Each native step is assigned to the interval over which the rain fell. IMERG time stamps mark the start of their half-hour, in mm/h, so a half-hour holds half its value. ERA5 time stamps mark the end of their hour, in metres: the UTC day *D* is the 24 accumulations ending from 01:00 of *D* to 00:00 of *D*+1, and the last one is the first step of the next month's store. As the Planetary Computer copy of ERA5 ends with 2020-12, the day 2020-12-31 cannot be completed and is left out, with a warning.

### Missing data

Nothing is gap-filled. A cell missing at any native step of a day is null for that day, and for every monthly statistic of its month; days and months cut by the edges of the period are not written. IMERG missing-value codes become null. ERA5 accumulations below zero, which are rounding, become 0.

### Area and grid

By default the area is the current region plus one native cell; **area** sets a box in WGS84 degrees instead. Every native cell whose footprint meets the box is imported, on its native grid (north-up, EPSG:4326). In a project that is not in WGS84, *r.import* reprojects with **resample**. The computational region is not changed.

### Transfer, rate and cache

The stores are Zarr arrays split into compressed chunks, and a chunk is the smallest unit that can be read. The chunk layout therefore sets the transfer, not the area:

| Source       | Chunk                           | Compressed size | Transfer for one month, any small area |
|--------------|---------------------------------|-----------------|----------------------------------------|
| imerg        | 12 half-hours x the whole globe | about 50 MB     | about 6.4 GB                           |
| era5         | 372 hours x 37.5 x 37.5 degrees | about 2 MB      | about 4 MB                             |
| terraclimate | 12 months x 42.7 x 42.7 degrees | about 10 MB     | about 10 MB a year                     |

Before downloading, the module counts the chunks it needs and measures a few of them; **-e** prints that estimate and exits. A run whose estimate exceeds **max_transfer** (MB, default 2000) stops with an error before any download. IMERG is practical over a fast connection only: a year of it is about 75 GB of transfer.

**rate** caps the download in kB/s, which keeps a slow line usable for other work.

From every chunk only the window of the area is kept. With **cache_dir**, those windows are stored (a few kB each) and reused by later runs over the same area and dates; a run that was stopped resumes where it was, without downloading again what it had already read.

## NOTES

The module reads the Zarr stores directly over HTTPS; it needs *numpy*, *numcodecs* and the GDAL Python bindings, but neither *xarray* nor an Azure file system library.

Progress is reported through the standard GRASS percentage, one step per month (one per request for TerraClimate).

## EXAMPLES

Monthly IMERG totals, wettest day and wet days for the current region:

``` sh
t.in.rainfall source=imerg start=2016-03 end=2016-04 \
    statistics=total,wettest_day,wet_days cache_dir=$HOME/RSDATA/rain_cache \
    max_transfer=15000
t.rast.list rain_imerg_wet_days
```

Estimate the transfer first:

``` sh
t.in.rainfall -e source=imerg start=2000-06 end=2021-05
```

Daily ERA5 rainfall for a box, capped at 300 kB/s:

``` sh
t.in.rainfall source=era5 step=daily start=2016-03-01 end=2016-03-31 \
    area=26.25,54.65,24.10,56.80 rate=300 cache_dir=$HOME/RSDATA/rain_cache
```

TerraClimate monthly precipitation since 1958:

``` sh
t.in.rainfall source=terraclimate start=1958-01 end=2021-12 \
    cache_dir=$HOME/RSDATA/rain_cache
```

## SEE ALSO

*[t.in.era5](t.in.era5.md), [t.rast.aggregate](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.html), [t.rast.list](https://grass.osgeo.org/grass-stable/manuals/t.rast.list.html), [t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*

## REFERENCES

- Huffman, G. J. et al. (2019). GPM IMERG Final Precipitation L3 Half Hourly 0.1 degree x 0.1 degree V06. Goddard Earth Sciences Data and Information Services Center (GES DISC). doi:10.5067/GPM/IMERG/3B-HH/06
- Hersbach, H. et al. (2020). The ERA5 global reanalysis. Quarterly Journal of the Royal Meteorological Society 146, 1999-2049. doi:10.1002/qj.3803
- Abatzoglou, J. T. et al. (2018). TerraClimate, a high-resolution global dataset of monthly climate and climatic water balance from 1958-2015. Scientific Data 5, 170191. doi:10.1038/sdata.2017.191
- Microsoft Planetary Computer: collections [gpm-imerg-hhr](https://planetarycomputer.microsoft.com/dataset/gpm-imerg-hhr), [era5-pds](https://planetarycomputer.microsoft.com/dataset/era5-pds), [terraclimate](https://planetarycomputer.microsoft.com/dataset/terraclimate).

## AUTHORS

Yann Chemin

<!-- source: t.in.rainfall.md -->

## DESCRIPTION

*t.in.rainfall* downloads rainfall from the [Microsoft Planetary
Computer](https://planetarycomputer.microsoft.com) for an area and a
period, aggregates it to the chosen time step and imports it as space-time
raster datasets (STRDS). No account is needed: the module asks the
Planetary Computer for a short-lived access token for each collection.

Three sources are available, chosen with **source**:

| Source | Collection | Variable | Grid | Native step | Period on the Planetary Computer |
|---|---|---|---|---|---|
| imerg | gpm-imerg-hhr | precipitationCal (GPM IMERG Final, V06) | 0.1 degree | half-hour | 2000-06-01 to 2021-05-31 |
| era5 | era5-pds | total precipitation (1-hour accumulation) | 0.25 degree | hour | 1979-01-01 to 2020-12-31 |
| terraclimate | terraclimate | ppt | 1/24 degree (about 4 km) | month | 1958-01 to 2021-12 |

The Planetary Computer copies end where the table says, even where the
datasets themselves continue at their producers (NASA GES DISC for IMERG,
the Copernicus Climate Data Store for ERA5, the University of Idaho for
TerraClimate). Use **-l** to print the table.

### Time steps and statistics

**step** sets the time step of the output maps:

- **native**: the dataset's own step, in mm per step (IMERG gives 1 440
  maps a month).
- **daily**: UTC days, the sum of the native steps. Only for imerg and
  era5.
- **monthly** (default): calendar months; the period is extended to whole
  months.

For a sub-daily source and **step=monthly**, **statistics** adds monthly
statistics computed from the UTC daily totals, each in its own STRDS:

- **total**: the monthly total (mm), STRDS *<output_prefix>_<source>*;
- **wettest_day**: the largest daily total of the month (mm), STRDS
  *<output_prefix>_<source>_wettest_day*;
- **wet_days**: the number of days at or above **wet_threshold** mm,
  STRDS *<output_prefix>_<source>_wet_days*.

Maps are named *<strds>_YYYYMM* (monthly), *<strds>_YYYYMMDD* (daily) or
*<strds>_YYYYMMDDHHMM* (native sub-daily), and are registered with their
time interval (start included, end excluded, UTC).

Each native step is assigned to the interval over which the rain fell.
IMERG time stamps mark the start of their half-hour, in mm/h, so a
half-hour holds half its value. ERA5 time stamps mark the end of their
hour, in metres: the UTC day *D* is the 24 accumulations ending from
01:00 of *D* to 00:00 of *D*+1, and the last one is the first step of the
next month's store. As the Planetary Computer copy of ERA5 ends with
2020-12, the day 2020-12-31 cannot be completed and is left out, with a
warning.

### Missing data

Nothing is gap-filled. A cell missing at any native step of a day is null
for that day, and for every monthly statistic of its month; days and
months cut by the edges of the period are not written. IMERG
missing-value codes become null. ERA5 accumulations below zero, which are
rounding, become 0.

### Area and grid

By default the area is the current region plus one native cell; **area**
sets a box in WGS84 degrees instead. Every native cell whose footprint
meets the box is imported, on its native grid (north-up, EPSG:4326). In a
project that is not in WGS84, *r.import* reprojects with **resample**.
The computational region is not changed.

### Transfer, rate and cache

The stores are Zarr arrays split into compressed chunks, and a chunk is
the smallest unit that can be read. The chunk layout therefore sets the
transfer, not the area:

| Source | Chunk | Compressed size | Transfer for one month, any small area |
|---|---|---|---|
| imerg | 12 half-hours x the whole globe | about 50 MB | about 6.4 GB |
| era5 | 372 hours x 37.5 x 37.5 degrees | about 2 MB | about 4 MB |
| terraclimate | 12 months x 42.7 x 42.7 degrees | about 10 MB | about 10 MB a year |

Before downloading, the module counts the chunks it needs and measures a
few of them; **-e** prints that estimate and exits. A run whose estimate
exceeds **max_transfer** (MB, default 2000) stops with an error before
any download. IMERG is practical over a fast connection only: a year of
it is about 75 GB of transfer.

**rate** caps the download in kB/s, which keeps a slow line usable for
other work.

From every chunk only the window of the area is kept. With
**cache_dir**, those windows are stored (a few kB each) and reused by
later runs over the same area and dates; a run that was stopped resumes
where it was, without downloading again what it had already read.

## NOTES

The module reads the Zarr stores directly over HTTPS; it needs *numpy*,
*numcodecs* and the GDAL Python bindings, but neither *xarray* nor an
Azure file system library.

Progress is reported through the standard GRASS percentage, one step per
month (one per request for TerraClimate).

## EXAMPLES

Monthly IMERG totals, wettest day and wet days for the current region:

```sh
t.in.rainfall source=imerg start=2016-03 end=2016-04 \
    statistics=total,wettest_day,wet_days cache_dir=$HOME/RSDATA/rain_cache \
    max_transfer=15000
t.rast.list rain_imerg_wet_days
```

Estimate the transfer first:

```sh
t.in.rainfall -e source=imerg start=2000-06 end=2021-05
```

Daily ERA5 rainfall for a box, capped at 300 kB/s:

```sh
t.in.rainfall source=era5 step=daily start=2016-03-01 end=2016-03-31 \
    area=26.25,54.65,24.10,56.80 rate=300 cache_dir=$HOME/RSDATA/rain_cache
```

TerraClimate monthly precipitation since 1958:

```sh
t.in.rainfall source=terraclimate start=1958-01 end=2021-12 \
    cache_dir=$HOME/RSDATA/rain_cache
```

## SEE ALSO

*[t.in.era5](t.in.era5.md),
[t.rast.aggregate](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.html),
[t.rast.list](https://grass.osgeo.org/grass-stable/manuals/t.rast.list.html),
[t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*

## REFERENCES

- Huffman, G. J. et al. (2019). GPM IMERG Final Precipitation L3 Half
  Hourly 0.1 degree x 0.1 degree V06. Goddard Earth Sciences Data and
  Information Services Center (GES DISC). doi:10.5067/GPM/IMERG/3B-HH/06
- Hersbach, H. et al. (2020). The ERA5 global reanalysis. Quarterly
  Journal of the Royal Meteorological Society 146, 1999-2049.
  doi:10.1002/qj.3803
- Abatzoglou, J. T. et al. (2018). TerraClimate, a high-resolution global
  dataset of monthly climate and climatic water balance from 1958-2015.
  Scientific Data 5, 170191. doi:10.1038/sdata.2017.191
- Microsoft Planetary Computer: collections
  [gpm-imerg-hhr](https://planetarycomputer.microsoft.com/dataset/gpm-imerg-hhr),
  [era5-pds](https://planetarycomputer.microsoft.com/dataset/era5-pds),
  [terraclimate](https://planetarycomputer.microsoft.com/dataset/terraclimate).

## AUTHORS

Yann Chemin

