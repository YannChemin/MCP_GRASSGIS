# v.in.csv

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.csv`
> **Language**: make, python. Entry point: `v.in.csv.py`.
> **Status**: local source; not necessarily published online.

(no description found in sources)

**Label**: Import a CSV file using pyproj for CRS transformation

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| latitude | string | yes | no |  | Name of column used as latitude |
| longitude | string | yes | no |  | Name of column used as longitude |
| crs | string | yes |  | EPSG:4326 | EPSG code (e.g. 4326 or EPSG:4326), WKT string, and PROJ string are recognized |
| limit | integer | no |  |  | Limit number of lines processed |
| int_columns | string | no | yes |  | Names of columns which are integers |
| real_columns | string | no | yes |  | Names of columns which are double floating point numbers (floats) |

## Source map

- `v.in.csv.py`: `get_current_crs@102`, `get_header_from_csv@111`, `names_to_sql_columns@125`, `get_tmp_file_name@153`, `main@165`

## Documentation found in the project

<!-- source: v.in.csv.html -->

## DESCRIPTION

*v.in.csv* imports rows from a CSV (Comma Separated Value) file into a vector map as points with attributes. The separator for CSV is comma (`,`) by default, but it can be set to any single character such as semicolon (`;`), pipe (`|`), or tabulator.

## NOTES

The module requires the "pyproj" Python package to work.

## EXAMPLES

The following imports CSV file called `latest_sites.csv` in the current directory into the current mapset as point vector map named `sampling_sites` using the default coordinate transformation from WGS84. Latitude and longitude are in columns `Site_Lat` and `Site_Long`.

<div class="code">

    v.in.csv input=latest_sites.csv output=sampling_sites latitude=Site_Lat longitude=Site_Long

</div>

## SEE ALSO

- *[v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html)* for the underlying module with finer control (but not coordinate transformation),
- *[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)* for an alternative CSV import using GDAL/OGR.

## AUTHOR

Vaclav Petras, [NCSU Center for Geospatial Analytics](https://cnr.ncsu.edu/geospatial/)

<!-- source: v.in.csv.md -->

## DESCRIPTION

*v.in.csv* imports rows from a CSV (Comma Separated Value) file into a
vector map as points with attributes. The separator for CSV is comma
(`,`) by default, but it can be set to any single character such as
semicolon (`;`), pipe (`|`), or tabulator.

## NOTES

The module requires the "pyproj" Python package to work.

## EXAMPLES

The following imports CSV file called `latest_sites.csv` in the current
directory into the current mapset as point vector map named
`sampling_sites` using the default coordinate transformation from WGS84.
Latitude and longitude are in columns `Site_Lat` and `Site_Long`.

```sh
v.in.csv input=latest_sites.csv output=sampling_sites latitude=Site_Lat longitude=Site_Long
```

## SEE ALSO

- *[v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html)*
    for the underlying module with finer control (but not coordinate
    transformation),
- *[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*
    for an alternative CSV import using GDAL/OGR.

## AUTHOR

Vaclav Petras, [NCSU Center for Geospatial
Analytics](https://cnr.ncsu.edu/geospatial/)

