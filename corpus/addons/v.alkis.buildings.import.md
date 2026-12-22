# v.alkis.buildings.import

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/v.alkis.buildings.import`
> **Language**: make, python. Entry point: `v.alkis.buildings.import.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports ALKIS building data (currently for Berlin, Brandenburg, Hessen, NRW, Sachsen) into GRASS DB

## Interface (from parser directives / C definitions)

Flags:

- `-d` keep downloads
- `-r` Restrict ALKIS building data import to current region

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output |  | yes |  |  |  |
| aoi_map |  | no |  |  | Vector map to restrict ALKIS building import to |
| local_data_dir |  | no |  |  | Directory with vector map of ALKIS buildings to import |
| file |  | no |  |  | Text file containing comma separated federal states to load ALKIS building data for |
| federal_state | string | no | yes |  | Federal state to load ALKIS building data for |
| dldir |  | no | yes |  | Path of folder for Download outputdata e.g./home/usr/alkis/output |

## Source map

- `v.alkis.buildings.import.py`: `cleanup@134`, `url_response@145`, `administrative_boundaries@169`, `download_alkis_buildings_nw@221`, `download_alkis_buildings_bb@274`, `download_alkis_buildings@337`, `import_single_alkis_source@383`, `change_col_text_type@467`, `import_shapefiles@509`, `patch_vector@584`, `import_local_data@599`, `cleanup_columns@665`, `main@706`

## Documentation found in the project

<!-- source: v.alkis.buildings.import.html -->

## DESCRIPTION

*v.alkis.buildings.import* downloads ALKIS building data and imports them into GRASS. Alternatively, local data can be imported. To download the data, the federal_state(s) of the area of interest has to be given. Either given in a text file, comma-separated for multiple federal_states (**file** option). Or given directly as input, comma-separated for multiple federal_states (**federal_state** option). Note: Importing all data for a complete federal state could fail, due to too small RAM. To avoid this, the data can be loaded for a smaller region, either by using the **aoi_map** option, or by using the **-r** flag. With **aoi_map**, the data are imported only for the given vector map (given in GRASS DB). With the **-r** flag, the data are imported only for the current set region.

Implemented federal state options are:

- Baden-Würrtemberg: only local data
- Berlin
- Brandenburg
- Hessen
- Nordrhein-Westfalen
- Sachsen

For local data import the parameter **local_data_dir** has to be given and the folder structure has to be as follows:

<div class="code">

    /path/to/ALKIS_buildings/
    ├── BW/*.gpkg
    └── NW/*.shp
    └── ...

</div>

If local data does not overlap with AOI, data will be downloaded from Open Data portals if federal state supports Open Data.

## REQUIREMENTS

<div class="code">

    py7zr

</div>

,

<div class="code">

    grass-gis-helpers

</div>

need to be installed.

## EXAMPLE

### Load all available ALKIS building data with federal state information given by **federal_state** option

<div class="code">

    v.alkis.buildings.import output=alkis_buildings federal_state=Nordrhein-Westfalen

</div>

### Load all available ALKIS building data with federal state information given by **file** option

<div class="code">

    v.check.bundesland input=polygon_aoi file=federal_state.txt
    v.alkis.buildings.import output=alkis_buildings file=federal_state.txt

</div>

With file content of `federal_state.txt`:

<div class="code">

    Berlin,Brandenburg

### Load ALKIS building data for AOI given by `aoi_map_example`

<div class="code">

    v.alkis.buildings.import output=alkis_buildings federal_state=Nordrhein-Westfalen aoi_map=aoi_map_example

</div>

### Load ALKIS building data for current set region

<div class="code">

    v.alkis.buildings.import output=alkis_buildings federal_state=Nordrhein-Westfalen -r

</div>

### Load ALKIS building data from local file

<div class="code">

    v.alkis.buildings.import aoi_map=AOI_BW output=buildings_bw federal_state=Baden-Württemberg local_data_dir=/path/to/ALKIS_buildings/

</div>

## SEE ALSO

*[v.import](v.import.html)*

## AUTHORS

Lina Krisztian, [mundialis](https://www.mundialis.de/) Anika Weinmann, [mundialis](https://www.mundialis.de/) Julia Haas, [mundialis](https://www.mundialis.de/)

</div>

<!-- source: v.alkis.buildings.import.md -->

## DESCRIPTION

*v.alkis.buildings.import* downloads ALKIS building data and imports
them into GRASS. Alternatively, local data can be imported. To download
the data, the federal_state(s) of the area of interest has to be given.
Either given in a text file, comma-separated for multiple federal_states
(**file** option). Or given directly as input, comma-separated for
multiple federal_states (**federal_state** option). Note: Importing all
data for a complete federal state could fail, due to too small RAM. To
avoid this, the data can be loaded for a smaller region, either by using
the **aoi_map** option, or by using the **-r** flag. With **aoi_map**,
the data are imported only for the given vector map (given in GRASS DB).
With the **-r** flag, the data are imported only for the current set region.

Implemented federal state options are:

- Baden-Würrtemberg: only local data
- Berlin
- Brandenburg
- Hessen
- Nordrhein-Westfalen
- Sachsen

For local data import the parameter **local_data_dir** has to be given
and the folder structure has to be as follows:

```sh
/path/to/ALKIS_buildings/
├── BW/*.gpkg
└── NW/*.shp
└── ...
```

If local data does not overlap with AOI, data will be downloaded from
Open Data portals if federal state supports Open Data.

## REQUIREMENTS

```sh
py7zr
```

,

```sh
grass-gis-helpers
```

need to be installed.

## EXAMPLE

### Load all available ALKIS building data with federal state information given by **federal_state** option

```sh
v.alkis.buildings.import output=alkis_buildings federal_state=Nordrhein-Westfalen
```

### Load all available ALKIS building data with federal state information given by **file** option

```sh
v.check.bundesland input=polygon_aoi file=federal_state.txt
v.alkis.buildings.import output=alkis_buildings file=federal_state.txt
```

With file content of `federal_state.txt`:

```sh
Berlin,Brandenburg
```

### Load ALKIS building data for AOI given by `aoi_map_example`

```sh
v.alkis.buildings.import output=alkis_buildings federal_state=Nordrhein-Westfalen aoi_map=aoi_map_example
```

### Load ALKIS building data for current set region

```sh
v.alkis.buildings.import output=alkis_buildings federal_state=Nordrhein-Westfalen -r
```

### Load ALKIS building data from local file

```sh
v.alkis.buildings.import aoi_map=AOI_BW output=buildings_bw federal_state=Baden-Württemberg local_data_dir=/path/to/ALKIS_buildings/
```

## SEE ALSO

*[v.import](v.import.md)*

## AUTHORS

Lina Krisztian, [mundialis](https://www.mundialis.de/) Anika Weinmann,
[mundialis](https://www.mundialis.de/) Julia Haas,
[mundialis](https://www.mundialis.de/)

