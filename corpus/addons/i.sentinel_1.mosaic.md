# i.sentinel_1.mosaic

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/i.sentinel_1/i.sentinel_1.mosaic`
> **Language**: make, python. Entry point: `i.sentinel_1.mosaic.py`.
> **Status**: local source; not necessarily published online.

Searches for Sentinel-1 scenes based on current region, downloads, preprocesses, imports and patches.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Apply speckle filter

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  |  |  |  | Full path to ESA scihub settings file (user, password) |
| asf_credentials |  |  |  |  | Full path to asf-credentials file |
| start | string |  |  |  | Time difference between start and end date must be within 60 days |
| end | string |  |  |  | Time difference between start and end date must be within 60 days |
| output |  | yes |  |  | Bandname suffix (e.g. Sigma0_VV_log/Sigma0_VH_log) will be added to output raster |
| outpath | string | no | no |  | Path to temporarily save downloaded files |
| bandname | string | yes | yes | Sigma0_VV,Sigma0_VH | Bands to be processed |
| external_dem | string | no | no |  | Path to locally stored DEM to perform terrain correction |

## Source map

- `i.sentinel_1.mosaic.py`: `cleanup@127`, `freeRAM@153`, `test_memory@180`, `transform_coord@190`, `move_pointa_towards_pointb@198`, `shrink_footprint@206`, `main@352`

## Documentation found in the project

<!-- source: i.sentinel_1.mosaic.html -->

## DESCRIPTION

*i.sentinel_1.mosaic* is a GRASS GIS addon to download and mosaic Sentinel-1 GRD Data based on the extent of the current computational region. It makes use of both ESA's Scientific Data Hub (to download footprints) as well as the Alaska Satellite Facility API (for Sentinel-1 data download). Login information for both platforms has to be provided. This workaround is necessary as the longterm archive from ESA's Data Hub allows only direct download of max. 1 year old data.  
The algorithm aims at using as few individual scenes as possible to reduce processing time. The footprint information from ESA's Scientific data hub is used to determine the combination of scenes that leads to full coverage while using the least number of scenes. The import is aborted if full coverage cannot be achieved with the given timerange.

## NOTES

If the time interval indicated by **start** and **end** is chosen too short, the computational region might not be fully covered. However, if the time interval is chosen too long, the addon requires more time to find the optimal combination of scenes. Due to the short revisit time of Sentinel-1, a time interval of 1-2 weeks to maximum 1 month should be sufficient to create a full coverage. It is advised first to try a short period of time and slowly increase the time interval if the data situation is not sufficient.

The available footprint data is usually larger than the actual scene coverage, as Sentinel-1 GRD data contains border noise which is removed during preprocessing.

![s1_footprint](s1_footprint_vs_actualscene.png)  
*Figure: Sentinel-1 scene and corresponding footprint (blue)*

This is accounted for in the addon by shrinking the footprints by 3km on each side in range direction before checking coverage of the current computational region.

## EXAMPLE

### Download, preprocess, and import a Sentinel-1 Mosaic

Download, preprocess, and import a Sentinel-1 Mosaic from the beginning of June 2017 based on the current computational region:

<div class="code">

    i.sentinel_1.mosaic settings=/path/to/esa_credentials asf_credentials=/path/to/asf_credentials start=2019-06-01 end=2019-06-15 output=S1_June_2019 outpath=/path/to/temporary/folder memory=6000 bandname=Sigma0_VV,Sigma0_VH

</div>

## REQUIREMENTS

- [i.sentinel toolset](i.sentinel.html) (addon)
- [i.sentinel_1.download_asf](i.sentinel_1.download_asf.html) (addon)
- [i.sentinel_1.import](i.sentinel_1.import.html) (addon)

## SEE ALSO

*[i.sentinel.download](i.sentinel.download.html), [i.sentinel_1.download_asf](i.sentinel_1.download_asf.html), [i.sentinel_1.import](i.sentinel_1.import.html), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: i.sentinel_1.mosaic.md -->

## DESCRIPTION

*i.sentinel_1.mosaic* is a GRASS GIS addon to download and mosaic
Sentinel-1 GRD Data based on the extent of the current computational
region. It makes use of both ESA's Scientific Data Hub (to download
footprints) as well as the Alaska Satellite Facility API (for Sentinel-1
data download). Login information for both platforms has to be provided.
This workaround is necessary as the longterm archive from ESA's Data Hub
allows only direct download of max. 1 year old data.  
The algorithm aims at using as few individual scenes as possible to
reduce processing time. The footprint information from ESA's Scientific
data hub is used to determine the combination of scenes that leads to
full coverage while using the least number of scenes. The import is
aborted if full coverage cannot be achieved with the given timerange.

## NOTES

If the time interval indicated by **start** and **end** is chosen too
short, the computational region might not be fully covered. However, if
the time interval is chosen too long, the addon requires more time to
find the optimal combination of scenes. Due to the short revisit time of
Sentinel-1, a time interval of 1-2 weeks to maximum 1 month should be
sufficient to create a full coverage. It is advised first to try a short
period of time and slowly increase the time interval if the data
situation is not sufficient.

The available footprint data is usually larger than the actual scene
coverage, as Sentinel-1 GRD data contains border noise which is removed
during preprocessing.

![image-alt](s1_footprint_vs_actualscene.png)  
*Figure: Sentinel-1 scene and corresponding footprint (blue)*

This is accounted for in the addon by shrinking the footprints by 3km on
each side in range direction before checking coverage of the current
computational region.

## EXAMPLE

### Download, preprocess, and import a Sentinel-1 Mosaic

Download, preprocess, and import a Sentinel-1 Mosaic from the beginning
of June 2017 based on the current computational region:

```sh
i.sentinel_1.mosaic settings=/path/to/esa_credentials asf_credentials=/path/to/asf_credentials start=2019-06-01 end=2019-06-15 output=S1_June_2019 outpath=/path/to/temporary/folder memory=6000 bandname=Sigma0_VV,Sigma0_VH
```

## REQUIREMENTS

- [i.sentinel toolset](i.sentinel.md) (addon)
- [i.sentinel_1.download_asf](i.sentinel_1.download_asf.md) (addon)
- [i.sentinel_1.import](i.sentinel_1.import.md) (addon)

## SEE ALSO

*[i.sentinel.download](i.sentinel.download.md),
[i.sentinel_1.download_asf](i.sentinel_1.download_asf.md),
[i.sentinel_1.import](i.sentinel_1.import.md),
[r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

