# t.sentinel.import

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.sentinel/t.sentinel.import`
> **Language**: make, python. Entry point: `t.sentinel.import.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports multiple Sentinel-2 scenes in parallel and creates a STRDS.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Import cloud masks as raster maps
- `-i` Resample 20/60m bands to 10m using r.resamp.interp
- `-f` Use footprint to set null values TODO!!!
- `-e` Use ESA-style scenename/s to download from USGS
- `-a` Run atmospheric correction with sen2cor before importing

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  | no |  |  | Full path to settings file (user, password) |
| clouds | integer | no |  | 100 | Maximum cloud cover percentage for Sentinel-2 scene |
| producttype | string | no |  | S2MSI2A | Sentinel-2 product type to filter |
| start | string | no |  |  | Start date ('YYYY-MM-DD') |
| end | string | no |  |  | End date ('YYYY-MM-DD') |
| datasource |  | no |  | ESA_COAH | Data-Hub to download scenes from |
| limit | integer | no |  |  | Maximum number of scenes to filter/download |
| s2names | string | no | yes |  | List of Sentinel-2 names or file with this list |
| sen2cor_path | string | no |  |  | e.g. /home/user/sen2cor |
| pattern | string | no | no |  | Band name pattern to import |
| name | string | no | no |  | Name of the output space time dataset |
| stvds_clouds | string | no | no |  | Name of the output cloudmask space time vector dataset. If not provided, it will be <strds_output>_clouds |
| strds_clouds | string | no | no |  | Name of the output cloudmask space time raster dataset. If not provided, it will be <strds_output>_clouds |
| directory | string | no | no |  | Directory to hold temporary files (they can be large) |
| extent | string | no | no | region | Data extent to use with i.sentinel.import |
| input_dir | string | no | no |  | If this option is used, no downloading will be performed. |
| nprocs | integer | no | no | 1 | Number of parallel processes to use |
| offset | integer | no |  |  | Offset to add to the Sentinel-2 bands to due to specific processing baseline (e.g. -1000) |

## Source map

- `t.sentinel.import.py`: `cleanup@250`, `test_nprocs_memory@267`, `freeRAM@291`, `main@318`

## Documentation found in the project

<!-- source: t.sentinel.import.html -->

## DESCRIPTION

*t.sentinel.import* is a GRASS GIS addon Python script to download and import the Sentinel-2 scenes and create a STRDS.

Since Sentinel-2 [Processing Baseline 4.0.0](https://forum.step.esa.int/t/info-introduction-of-additional-radiometric-offset-in-pb04-00-products/35431), a systematic offset has been introduced to all reflectance values.  
To account for this, the **offset** option allows the user to indicate how reflectance data should be corrected (e.g. -1000).

When using the *-c* flag to import cloud masks, the user may define the type and name of the  
cloud STDS to be imported by the *stvds_clouds*/*strds_clouds* option. If only the *-c* flag is given, a cloud STVDS is imported and named *\[strds_output\]\_clouds*

## EXAMPLE

<div class="code">

    t.sentinel.import s2names=s2names2.txt settings=/mnt/pgpass/.sentinel.txt \
      nprocs=7 memory=8000 -c pattern='B0(4|8)_10m' strds_output=test

</div>

## SEE ALSO

*[i.sentinel.download](i.sentinel.download.html), [i.sentinel.import](i.sentinel.import.html), [i.sentinel.parallel.download](i.sentinel.parallel.download.html), [i.sentinel-2.sen2cor.html](i.sentinel-2.sen2cor.html), [i.sentinel.import.worker](i.sentinel.import.worker.html), [t.create](t.create.html), [t.register](t.register.html)*

## REQUIREMENTS

If atmospheric correction should be run using the **-a** flag, [Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/) needs to be installed. For additional information, see [i.sentinel-2.sen2cor](i.sentinel-2.sen2cor.html).

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.sentinel.import.md -->

## DESCRIPTION

*t.sentinel.import* is a GRASS GIS addon Python script to download and
import the Sentinel-2 scenes and create a STRDS.

Since Sentinel-2 [Processing Baseline
4.0.0](https://forum.step.esa.int/t/info-introduction-of-additional-radiometric-offset-in-pb04-00-products/35431),
a systematic offset has been introduced to all reflectance values.  
To account for this, the **offset** option allows the user to indicate
how reflectance data should be corrected (e.g. -1000).

When using the *-c* flag to import cloud masks, the user may define the
type and name of the  
cloud STDS to be imported by the *stvds_clouds*/*strds_clouds* option.
If only the *-c* flag is given, a cloud STVDS is imported and named
*\[strds_output\]\_clouds*

## EXAMPLE

```sh
t.sentinel.import s2names=s2names2.txt settings=/mnt/pgpass/.sentinel.txt \
  nprocs=7 memory=8000 -c pattern='B0(4|8)_10m' strds_output=test
```

## SEE ALSO

*[i.sentinel.download](i.sentinel.download.md),
[i.sentinel.import](i.sentinel.import.md),
[i.sentinel.parallel.download](i.sentinel.parallel.download.md),
[i.sentinel-2.sen2cor.html](i.sentinel-2.sen2cor.md),
[i.sentinel.import.worker](i.sentinel.import.worker.md),
[t.create](t.create.md), [t.register](t.register.md)*

## REQUIREMENTS

If atmospheric correction should be run using the **-a** flag,
[Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/)
needs to be installed. For additional information, see
[i.sentinel-2.sen2cor](i.sentinel-2.sen2cor.md).

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

