# i.sentinel_1.change

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/i.sentinel_1/i.sentinel_1.change`
> **Language**: make, python. Entry point: `i.sentinel_1.change.py`.
> **Status**: local source; not necessarily published online.

Extracts changes from Sentinel-1 Scenes from two dates.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| date1_vv |  |  |  |  | Input raster map of first date in VV polarization (dB) |
| date1_vh |  |  |  |  | Input raster map of first date in VH polarization (dB) |
| date2_vv |  |  |  |  | Input raster map of second date in VV polarization (dB) |
| date2_vh |  |  |  |  | Input raster map of second date in VH polarization (dB) |
| change_threshold | double |  |  | 0.75 | Minimum change in ratio (date2/date1) map to be considered (all areas with values from (1-<change_threshold>) to (1+<change_threshold>) will be considered unchanged) |
| min_size | double |  |  | 1.0 | Minimum size of identified changed areas in ha |
| output |  |  |  |  | Output raster map containing areas of change |

## Source map

- `i.sentinel_1.change.py`: `cleanup@78`, `main@86`

## Documentation found in the project

<!-- source: i.sentinel_1.change.html -->

## DESCRIPTION

*i.sentinel_1.change* is a GRASS GIS addon that extracts areas of changed backscatter values from two Sentinel-1 input scenes. The input backscatter values are expected in dB scale. The addon calculates two polarisation ratios (date2_vv/date1_vv and date2_vh/date1_vh), smoothes them with a median filter in [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html) and applies the user-defined thresholds 1+**change_threshold** and 1-**change_threshold** to identify areas of change. For example, a **change_threshold** of 0.5 would mean that areas with a ratio \<= 0.5 are identified as signal decrease, and areas with a ratio of \>= 1.5 are identified as signal increase.

## EXAMPLE

<div class="code">

    i.sentinel_1.change date1_vv=Date1_Sigma0_VV_log date1_vh=Date1_Sigma0_VH_log date2_vv=Date2_Sigma0_VV_log date2_vh=Date2_Sigma0_VH_log output=changed_areas change_threshold=0.75 min_size=1.0 --o

</div>

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html), [r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: i.sentinel_1.change.md -->

## DESCRIPTION

*i.sentinel_1.change* is a GRASS GIS addon that extracts areas of
changed backscatter values from two Sentinel-1 input scenes. The input
backscatter values are expected in dB scale. The addon calculates two
polarisation ratios (date2_vv/date1_vv and date2_vh/date1_vh), smoothes
them with a median filter in
[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)
and applies the user-defined thresholds 1+**change_threshold** and
1-**change_threshold** to identify areas of change. For example, a
**change_threshold** of 0.5 would mean that areas with a ratio \<= 0.5
are identified as signal decrease, and areas with a ratio of \>= 1.5 are
identified as signal increase.

## EXAMPLE

```sh
i.sentinel_1.change date1_vv=Date1_Sigma0_VV_log date1_vh=Date1_Sigma0_VH_log date2_vv=Date2_Sigma0_VV_log date2_vh=Date2_Sigma0_VH_log output=changed_areas change_threshold=0.75 min_size=1.0 --o
```

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html),
[r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html),
[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html),
[r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

