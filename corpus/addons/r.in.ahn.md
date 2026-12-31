# r.in.ahn

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.in.ahn`
> **Language**: make, python. Entry point: `r.in.ahn.py`.
> **Status**: local source; not necessarily published online.

Imports dtm, dsm, chm or laz from the AHN (Actueel Hoogtebestand Nederland (AHN), versions 2–6.

## Interface (from parser directives / C definitions)

Flags:

- `-g` After downloading and importing, set the region back to the original computation region.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| product | string | yes |  |  | Choose which product to download (dtm, dsm or chm) |
| version | string | yes |  | 4 | AHN version to download |
| resolution | double | yes |  | 0.5 | Resolution in meters (0.5 or 5) |
| directory |  | no |  |  | Output directory to which the LAZ data is downloaded (default = working directory) |
| laz_files |  | no |  |  | Save the path + names of the downloaded LAZ files to a file |
| max_inputs | integer | no |  | 250 | Larger values reduce number of intermediate batches but may exceed OS command length limits |

## Source map

- `r.in.ahn.py`: `cleanup@126`, `create_unique_name@144`, `create_temporary_name@151`, `get_tile_url@160`, `overlap_with_ahn@218`, `tiles_for_region@272`, `_import_tile@303`, `_download_laz_tile@334`, `patch_in_batches@356`, `grass_version_at_least@475`, `import_product@493`, `main@732`

## Documentation found in the project

<!-- source: r.in.ahn.html -->

## DESCRIPTION

*r.in.ahn* r.in.ahn imports elevation data from the Actueel Hoogtebestand Nederland (AHN). AHN is the national digital elevation model of the Netherlands and provides both a digital terrain model (DTM) and a digital surface model (DSM) at resolutions of 0.5 m and 5 m. The dataset is available in multiple versions (AHN2 through AHN6), each corresponding to a different acquisition period and processing specification. An overview of these versions is provided on the [AHN](https://www.ahn.nl) website.

The user specifies the AHN version, the product (*dtm*, *dsm*, or *chm*), and the desired resolution. When chm is selected, the module first downloads and imports both the DTM and DSM and then computes the canopy height model (CHM) as the difference between DSM and DTM. In this case, all three layers are retained and written to the mapset using the user-defined output name with the suffixes *\_dtm*, *\_dsm*, or *\_chm*.

The module determines which 1 × 1 km tiles intersect the current computational region, downloads the required tiles, imports them into the GRASS mapset and combines them in one layer. During this process, the computational region is (temporarily) adjusted so that the imported raster aligns with the native AHN grid and uses the selected resolution. The resulting raster always covers the original region (or the portion overlapping the AHN extent). When the **-g** flag is used, the original computational region is restored after the import is completed.

In addition to the three raster products, users may also download the LiDAR point cloud tiles by selecting the laz product option. This retrieves the 1 × 1 km LAZ files and stores them in a user-specified directory; if no directory is provided, the files are saved in the current working directory. Optionally, the module can write the file paths and filenames of the downloaded tiles to a CSV file for later reference. Unlike the raster products, LAZ tiles are not imported into GRASS automatically. Users may import the point data afterwards using standard GRASS tools such as *v.in.pdal* for vector point clouds or *r.in.pdal* for generating raster products directly from the LAZ files.

## NOTE

This module can only be used in a location based on the Amersfoort / RD New coordinate reference system (EPSG:28992). Running it in a location with a different CRS will result in an error.

The computational region is modified during import to ensure that the resulting raster aligns with the AHN grid and matches the chosen resolution (0.5 m or 5 m). If the **-g** flag is provided, the region is reset to its original extent after the import.

All AHN versions are provided as 1 x 1 km tiles. Earlier datasets (AHN2 -AHN5), originally published as larger map sheets (5 x 6.25 km), have been reprocessed as 1 x 1 km tiles following the AHN6 specification. In the 0.5 m DTM, cell values represent an unweighted average of ground-level points; in the 0.5 m DSM, cell values represent the highest point. The earlier versions retain the original differences related to high-voltage structures: AHN4 DSM excludes high-voltage power lines but includes pylons, while AHN2 and AHN3 DSM include both lines and pylons. See the documentation on the [AHN dataroom](https://www.ahn.nl/dataroom)

Versions 5 and 6 do not cover the whole of the Netherlands yet. Check the [AHN website](https://www.ahn.nl/) for information about which parts are covered.

## EXAMPLE

### Example 1

Import the DTM for Fort Crèvecoeur, an fortress where the river *Old Dieze* flows into the *Maas* river.

<div class="code">

    # Set the region for Fort Crèvecoeur
    g.region n=416562 s=415957 w=145900 e=147003 res=0.5

    # Download the DSM
    r.in.ahn product=dtm output=dtm_crevecoeur resolution=0.5 version=4

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_ahn_01.png" data-border="0" width="600" alt="r.in.ahn example" />](r_in_ahn_01.png)  
*Figure: DTM map of Fort Crèvecoeur*

</div>

### Example 2

Import the DSM version 5 with a resolution of 5 meter. Set the **-g flag** flag to keep the current computation region after importing the requested data. Note, the imported data will still have the resolution of, and will be aligned to, the original AHN data.

<div class="code">

    r.in.ahn -g product=dsm output=dsm_crevecoeur resolution=5 version=4

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_ahn_02.png" data-border="0" width="600" alt="r.in.ahn example" />](r_in_ahn_02.png)  
*Figure: DSM map of Fort Crèvecoeur with a resolution of 5m.*

</div>

### Example 3

Import the CHM based on version 4 of DTM and DSM with a resolution of 0.5 meter.

<div class="code">

    r.in.ahn product=chm output=chm_crevecoeur resolution=0.5 version=4

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_ahn_03.png" data-border="0" width="600" alt="r.in.ahn example" />](r_in_ahn_03.png)  
*Figure: CHM map of Fort Crèvecoeur*

</div>

## REFERENCES

See the [AHN](https://ahn.nl) webpage for more information about the AHN data (in Dutch).

## SEE ALSO

*[r.in.srtm](https://grass.osgeo.org/grass-stable/manuals/r.in.srtm.html), [r.in.nasadem](https://grass.osgeo.org/grass-stable/manuals/r.in.nasadem.html), [r.in.pdal](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html), [v.in.pdal](https://grass.osgeo.org/grass-stable/manuals/v.in.pdal.html)*

## AUTHOR

Paulo van Breugel \| [HAS green academy](https://has.nl), University of Applied Sciences \| [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/) \| [Innovative Bio-Monitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/) \| Contact: [Ecodiv.earth](https://ecodiv.earth)

<!-- source: r.in.ahn.md -->

## DESCRIPTION

*r.in.ahn* imports elevation data from the Actueel Hoogtebestand Nederland (AHN).
AHN is the national digital elevation model of the Netherlands and provides
both a digital terrain model (DTM) and a digital surface model (DSM) at
resolutions of 0.5 m and 5 m. In addition, the original LAZ point data is
available for download. The dataset is available in multiple versions
(AHN2 through AHN6), each corresponding to a different acquisition period and
processing specification. An overview of these versions is provided on the
[AHN](https://www.ahn.nl) website.

The user specifies the AHN version, the product (*dtm*, *dsm*, *chm*), and the
desired resolution. When chm is selected, the module first downloads and
imports both the DTM and DSM and then computes the canopy height model (CHM) as
the difference between DSM and DTM. In this case, all three layers are retained
and written to the mapset using the user-defined output name with the suffixes
*_dtm*, *_dsm*, and *_chm*.

The module determines which 1 × 1 km tiles intersect the current computational
region, downloads the required tiles, imports them into the GRASS mapset and
combines them in one layer. During this process, the computational region is
(temporarily) adjusted so that the imported raster aligns with the native AHN
grid and uses the selected resolution. The resulting raster always covers the
original region (or the portion overlapping the AHN extent). When the **-g** flag
is used, the original computational region is restored after the import is
completed.

In addition to the three raster products, users may also download the LiDAR
point cloud tiles by selecting the laz product option. This retrieves the 1 × 1
km LAZ files and stores them in a user-specified directory; if no directory is
provided, the files are saved in the current working directory. Optionally, the
module can write the file paths and filenames of the downloaded tiles to a CSV
file for later reference. Unlike the raster products, LAZ tiles are not
imported into GRASS automatically. Users may import the point data afterwards
using standard GRASS tools such as *v.in.pdal* for vector point clouds or
*r.in.pdal* for generating raster products directly from the LAZ files.

## NOTE

This module can only be used in a location based on the Amersfoort / RD New
coordinate reference system (EPSG:28992). Running it in a location with a
different CRS will result in an error.

The computational region is modified during import to ensure that the resulting
raster aligns with the AHN grid and matches the chosen resolution (0.5 m or 5
m). If the **-g** flag is provided, the region is reset to its original extent
after the import.

All AHN versions are provided as 1 × 1 km tiles. Earlier datasets (AHN2–AHN5),
originally published as larger map sheets (5 × 6.25 km), have been reprocessed
as 1 × 1 km tiles following the AHN6 specification. In the 0.5 m DTM, cell
values represent an unweighted average of ground-level points; in the 0.5 m
DSM, cell values represent the highest point. The earlier versions retain the
original differences related to high-voltage structures: AHN4 DSM excludes
high-voltage power lines but includes pylons, while AHN2 and AHN3 DSM include
both lines and pylons. See the documentation on the [AHN
dataroom](https://www.ahn.nl/dataroom)

The module downloads tiles directly from the AHN object-storage service. The
earlier WCS-based download method and the option to retrieve complete map
sheets are no longer supported.

If a MASK is present, it is preserved, although, consistent with GRASS
behavior, it does not alter the imported DTM or DSM. However, when computing
the CHM, the MASK is applied to the DSM–DTM calculation, and the resulting CHM
will contain NULL values outside the MASKed area.

Versions 5 and 6 do not cover the whole of the Netherlands yet. Check the
[AHN website](https://www.ahn.nl/) for information about which parts are covered.

## EXAMPLES

### Example 1

Import the DTM for Fort Crèvecoeur, an fortress where the river *Old
Dieze* flows into the *Maas* river.

```sh
# Set the region for Fort Crèvecoeur
g.region n=416562 s=415957 w=145900 e=147003 res=0.5

# Download the DSM
r.in.ahn product=dtm output=dtm_crevecoeur resolution=0.5 version=4
```

![image-alt](r.in.ahn example)](r_in_ahn_01.png)
*Figure: DTM map of Fort Crèvecoeur*

### Example 2

Import the DSM version 5 with a resolution of 5 meter. Set the **-g** flag to
keep the current computation region after importing the requested data. Note,
the imported data will still have the resolution of, and will be aligned to,
the original AHN data.

```sh
# Download the DSM
r.in.ahn -g product=dsm output=dsm_crevecoeur resolution=5 version=5
```

[![image-alt](r.in.ahn example)](r_in_ahn_02.png)
*Figure: DSM map of Fort Crèvecoeur*

### Example 3

Import the CHM based on version 4 of DTM and DSM with a resolution of 0.5 meter.

```sh
r.in.ahn product=chm output=chm_crevecoeur resolution=0.5 version=4
```

[![image-alt](r.in.ahn example)](r_in_ahn_03.png)
*Figure: CHM map of Fort Crèvecoeur*

## REFERENCES

See the [AHN](https://www.ahn.nl) webpage for more information about the AHN
data (in Dutch).

## SEE ALSO

*[r.in.srtm](https://grass.osgeo.org/grass-stable/manuals/r.in.srtm.html),
[r.in.nasadem](https://grass.osgeo.org/grass-stable/manuals/r.in.nasadem.html),
[r.in.pdal](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html),
[v.in.pdal](https://grass.osgeo.org/grass-stable/manuals/v.in.pdal.html)*

## AUTHOR

Paulo van Breugel | [HAS green academy](https://has.nl), University of
Applied Sciences | [Climate-robust Landscapes research
group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)
| [Innovative Bio-Monitoring research
group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/)
| Contact: [Ecodiv.earth](https://ecodiv.earth)

