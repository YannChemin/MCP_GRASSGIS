# m.csv.clean

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/misc/m.csv.clean`
> **Language**: make, python. Entry point: `m.csv.clean.py`.
> **Status**: local source; not necessarily published online.

Creates CSV files which are ready to used in GRASS GIS

**Label**: Creates a cleaned-up copy a CSV files

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| prefix | string | yes |  | col_ | Prefix itself must start with a letter of English alphabeth |
| recognized_date | string | no | yes |  | For example, %m/%d/%Y,%m/%d/%y matches 7/30/2021 and 7/30/21 |
| clean_date | string | no |  | date_%Y-%m-%d | For example, %Y-%m-%d for 2021-07-30 |
| missing_names | string | yes |  | column | If only one is provided, but more than one is need, underscore and column number is added |
| cell_clean | string | no | yes | strip_whitespace,collapse_whitespace | If only one is provided, but more than one is need, underscore and column number is added |

## Source map

- `m.csv.clean.py`: `collapse_whitespace@109`, `minimize_whitespace@120`, `reformat_date@131`, `main@147`

## Documentation found in the project

<!-- source: m.csv.clean.html -->

## DESCRIPTION

*m.csv.clean* reads a CSV (Comma Separated Value) file, cleans it, and writes a new CSV file. The separator for CSV is comma (`,`) by default, but it can be set to any single character such as semicolon (`;`), pipe (`|`), or tabulator.

## NOTES

Originally, the name for this module was supposed to be *m.csv.polish* and the module was to be accompanied with module named *m.csv.czech* for checking the state of the CSV.

## EXAMPLES

### In GRASS GIS shell

The following would apply all the default fixes to the the file `sampling_sites_raw.csv` and output a cleaned file `sampling_sites.csv`:

<div class="code">

    m.csv.clean input=sampling_sites_raw.csv output=sampling_sites.csv

</div>

### In any shell

The module is not using any information from the current location and mapset, so it is very easy to run it with an adhoc temporary location by executing a `grass --exec` command:

<div class="code">

    grass --tmp-project XY --exec m.csv.clean input=sampling_sites_raw.csv output=sampling_sites.csv

</div>

## SEE ALSO

- *[v.in.csv](v.in.csv.html)* for an addon module for importing CSV as vector points with coordinate transformation,
- *[v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html)* for importing CSV as vector points with different approach,
- *[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)* for an alternative CSV import using GDAL/OGR.

## AUTHOR

Vaclav Petras, [NCSU Center for Geospatial Analytics](https://cnr.ncsu.edu/geospatial)

<!-- source: m.csv.clean.md -->

## DESCRIPTION

*m.csv.clean* reads a CSV (Comma Separated Value) file, cleans it, and
writes a new CSV file. The separator for CSV is comma (`,`) by default,
but it can be set to any single character such as semicolon (`;`), pipe
(`|`), or tabulator.

## NOTES

Originally, the name for this module was supposed to be *m.csv.polish*
and the module was to be accompanied with module named *m.csv.czech* for
checking the state of the CSV.

## EXAMPLES

### In GRASS GIS shell

The following would apply all the default fixes to the the file
`sampling_sites_raw.csv` and output a cleaned file `sampling_sites.csv`:

```sh
m.csv.clean input=sampling_sites_raw.csv output=sampling_sites.csv
```

### In any shell

The module is not using any information from the current location and
mapset, so it is very easy to run it with an adhoc temporary location by
executing a `grass --exec` command:

```sh
grass --tmp-project XY --exec m.csv.clean input=sampling_sites_raw.csv output=sampling_sites.csv
```

## SEE ALSO

- *[v.in.csv](v.in.csv.md)* for an addon module for importing CSV as
    vector points with coordinate transformation,
- *[v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html)*
    for importing CSV as vector points with different approach,
- *[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*
    for an alternative CSV import using GDAL/OGR.

## AUTHOR

Vaclav Petras, [NCSU Center for Geospatial
Analytics](https://cnr.ncsu.edu/geospatial)

