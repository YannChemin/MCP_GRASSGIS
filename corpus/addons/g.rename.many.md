# g.rename.many

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/general/g.rename.many`
> **Language**: make, python. Entry point: `g.rename.many.py`.
> **Status**: local source; not necessarily published online.

Renames multiple maps in the current mapset.

## Interface (from parser directives / C definitions)

Flags:

- `-s` By default a file format check is performed and existence of map is checked before the actual renaming. This requires going through each file two times. It might be advantageous to disable the checks for renames of large number of maps. However, when this flag is used an error occurs, some maps might be renamed while some others not.
- `-d` This will only perform the file format and map existence checks but it will not do the actual rename. This is useful when writing the file with renames.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| raster |  | no | no |  | Format of the file is one raster map per line. Old name first, new name second (separated by comma by default) |
| raster_3d |  | no | no |  | Format of the file is one raster map per line. Old name first, new name second (separated by comma by default) |
| vector |  | no | no |  | Format of the file is one vector map per line. Old name first, new name second (separated by comma by default) |

## Source map

- `g.rename.many.py`: `get_current_mapset@89`, `map_exists@98`, `check_file@150`, `rename_from_file@185`, `main@206`

## Documentation found in the project

<!-- source: g.rename.many.html -->

## DESCRIPTION

*g.rename.many* renames multiple maps at once using *[g.rename](https://grass.osgeo.org/grass-stable/manuals/g.rename.html)* module. Old and new names are read from a text file. The file format is a simple CSV (comma separated values) format with no text delimiter (e.g. no quotes around cell content). Comma is a default cell delimiter but it can be changed to anything.

Possible use cases include:

- renaming maps named in a certain language to English when data were obtained at national level but the futher collaboration is international
- renaming provided sample maps with English names to a national language for educational purposes in case English is not appropriate
- preparation of a [GRASS GIS Standardized Sample Dataset](https://grasswiki.osgeo.org/wiki/GRASS_GIS_Standardized_Sample_Datasets) which requires a certain set of standardized names

## EXAMPLE

### Renaming rasters

First prepare a file with names of raster maps to be renamed. The file can be prepared in spreadsheet application (and saved as CSV with cell delimiter comma and no text delimiter) or as a text file in any (plain) text editor. In any case, the result should be a plain text file with format and content similar to the following sample:

<div class="code">

    landuse96_28m,landuse
    geology_30m,geology
    soilsID,soils

</div>

Once the file is prepared, the module can be called:

<div class="code">

    g.rename.many raster=raster_names.csv

</div>

This example worked only with raster maps. However multiple files, one for each map type, can be used at once.

### Creating a file with current names

A template for renaming can be prepared using *[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)* module, for example in command line (bash syntax):

<div class="code">

    g.list type=raster mapset=. sep=",
    " > raster_names.csv

</div>

Note that we are using only maps in a current Mapset because these are the only ones we can rename.

With some further processing file template can be made more complete by including map names twice (bash syntax):

<div class="code">

    g.list type=raster mapset=. | sed -e "s/\(.*\)/\1,\1/g" > raster_names.csv

</div>

The *sed* expression used here takes whatever is on a line on input and puts it twice on one line on the output separated by comma.

## SEE ALSO

*[g.rename](https://grass.osgeo.org/grass-stable/manuals/g.rename.html), [g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)*

## AUTHOR

Vaclav Petras, [NCSU OSGeoREL](https://geospatial.ncsu.edu/osgeorel/)

<!-- source: g.rename.many.md -->

## DESCRIPTION

*g.rename.many* renames multiple maps at once using
*[g.rename](https://grass.osgeo.org/grass-stable/manuals/g.rename.html)*
module. Old and new names are read from a text file. The file format is
a simple CSV (comma separated values) format with no text delimiter
(e.g. no quotes around cell content). Comma is a default cell delimiter
but it can be changed to anything.

Possible use cases include:

- renaming maps named in a certain language to English when data were
    obtained at national level but the futher collaboration is
    international
- renaming provided sample maps with English names to a national
    language for educational purposes in case English is not appropriate
- preparation of a [GRASS GIS Standardized Sample
    Dataset](https://grasswiki.osgeo.org/wiki/GRASS_GIS_Standardized_Sample_Datasets)
    which requires a certain set of standardized names

## EXAMPLE

### Renaming rasters

First prepare a file with names of raster maps to be renamed. The file
can be prepared in spreadsheet application (and saved as CSV with cell
delimiter comma and no text delimiter) or as a text file in any (plain)
text editor. In any case, the result should be a plain text file with
format and content similar to the following sample:

```csv
landuse96_28m,landuse
geology_30m,geology
soilsID,soils
```

Once the file is prepared, the module can be called:

```sh
g.rename.many raster=raster_names.csv
```

This example worked only with raster maps. However multiple files, one
for each map type, can be used at once.

### Creating a file with current names

A template for renaming can be prepared using
*[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)*
module, for example in command line (bash syntax):

```sh
g.list type=raster mapset=. sep=",
" > raster_names.csv
```

Note that we are using only maps in a current Mapset because these are
the only ones we can rename.

With some further processing file template can be made more complete by
including map names twice (bash syntax):

```sh
g.list type=raster mapset=. | sed -e "s/\(.*\)/\1,\1/g" > raster_names.csv
```

The *sed* expression used here takes whatever is on a line on input and
puts it twice on one line on the output separated by comma.

## SEE ALSO

*[g.rename](https://grass.osgeo.org/grass-stable/manuals/g.rename.html),
[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)*

## AUTHOR

Vaclav Petras, [NCSU OSGeoREL](https://geospatial.ncsu.edu/osgeorel/)

