# t.in.eoarchive

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.in.eoarchive`
> **Language**: make, python. Entry point: `t.in.eoarchive.py`.
> **Status**: local source; also in grass-addons (online).

Imports an EO collection from an archive as STRDS

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| start | string | no | no |  | Start date ('YYYY-MM-DD') |
| end | string | no | no |  | End date ('YYYY-MM-DD') |
| bands | string | no | no |  | Bands to import |
| wfs_mgrs | string | no | no | https://geoserver.mundialis.de/geoserver/sentinel/wfs? | WFS for the Military Grid Reference System (MGRS, UTM grid system) |
| wfs_name | string | no | no | sentinel:mgrs | WFS layer name of the Military Grid Reference System (MGRS, UTM grid system) |
| collection | string | yes | no | S2-L2A-MAJA | Currently only S2-L2A-MAJA is supported |
| archive | string | yes | no | eolab | Currently only eolab is supported |
| mountpoint | string | yes | no | /codede | Name of the mountpoint where Sentinel data is mounted |

## Source map

- `t.in.eoarchive.py`: `cleanup@158`, `createTMPlocation@182`, `get_actual_location@220`, `get_utmcells@237`, `check_start_end@276`, `test_nprocs_memory@312`, `freeRAM@341`, `browse_eolab_collection@368`, `import_raster@453`, `import_parallel@509`, `main@526`

## Documentation found in the project

<!-- source: t.in.eoarchive.html -->

## DESCRIPTION

*t.in.eoarchive* is a GRASS GIS addon python script to import a spatial and temporal subset of a EO collection from a given archive into GRASS as STRDS. Currently only the EOLAB archive and only the Sentinel-2 MAJA collection is supported.

The spatial subset is defined by the current computational region, while the temporal subset is defined by the **start** and **end** parameters. If the **start** parameter is omitted, the earliest date with available data is assumed as **start**. If the **end** parameter is omitted, today's date is assumed as **end**.

The path to the mounted data directory can be defined by the **mountpoint** parameter.

The resulting STRDS will contain semantic labels according to the user defined **bands**

## EXAMPLE

Import bands 4,8 as well as the cloudmask for July 2022 of the Sentinel-2 L2A MAJA collection of the EOLAB archive that is available via the /codede mountpoint

<div class="code">

    t.in.eoarchive start=2022-07-01 end=2022-07-31 bands=S2_B4,S2_B8,S2_CLM output=S2_july_2022 mountpoint=/codede archive=eolab collection=S2-L2A-MAJA

</div>

## SEE ALSO

*[r.import](r.import.html) [t.create](t.create.html) [t.register](t.register.html) [r.semantic.label](r.semantic.label.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

<!-- source: t.in.eoarchive.md -->

## DESCRIPTION

*t.in.eoarchive* is a GRASS GIS addon python script to import a spatial
and temporal subset of a EO collection from a given archive into GRASS
as STRDS. Currently only the EOLAB archive and only the Sentinel-2 MAJA
collection is supported.

The spatial subset is defined by the current computational region, while
the temporal subset is defined by the **start** and **end** parameters.
If the **start** parameter is omitted, the earliest date with available
data is assumed as **start**. If the **end** parameter is omitted,
today's date is assumed as **end**.

The path to the mounted data directory can be defined by the
**mountpoint** parameter.

The resulting STRDS will contain semantic labels according to the user
defined **bands**

## EXAMPLE

Import bands 4,8 as well as the cloudmask for July 2022 of the
Sentinel-2 L2A MAJA collection of the EOLAB archive that is available
via the /codede mountpoint

```sh
t.in.eoarchive start=2022-07-01 end=2022-07-31 bands=S2_B4,S2_B8,S2_CLM output=S2_july_2022 mountpoint=/codede archive=eolab collection=S2-L2A-MAJA
```

## SEE ALSO

*[r.import](r.import.md) [t.create](t.create.md)
[t.register](t.register.md) [r.semantic.label](r.semantic.label.md)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

