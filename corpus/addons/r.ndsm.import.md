# r.ndsm.import

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.dem.import`
> **Language**: make, python. Entry point: `r.ndsm.import/r.ndsm.import.py`.
> **Status**: local source; also in grass-addons (online).

Downloads DSM and DTM for specified federal state and aoi and creates a single file of a normalised DSM.

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/keywords.html#raster), import](https://grass.osgeo.org/grass-stable/manuals/keywords.html#import), elevation](https://grass.osgeo.org/grass-stable/manuals/keywords.html#elevation)

## Interface (from parser directives / C definitions)

Flags:

- `-k` keep downloaded data in the downloaddirectory
- `-r` Use native data resolution
- `-o` For local data import: if no matching local data found, try to access via open data portal
- `-n` For local data import: no federal state folder in local_data_dir needed (works only if not for another federal state data should be downloaded)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set region |
| federal_state | string | no | yes |  | Federal state(s) related to the area of interest e.g.:"Nordrhein-Westfalen" |
| federal_state_file |  | no |  |  | Path to text file containing the federal state(s) related to the area of interest |
| local_data_dir_ndsm |  | no |  |  | Directory with raster map of nDSMs to import (e.g. VRT) |
| local_data_dir_idsm |  | no |  |  | Directory with raster map of iDSMs to import (e.g. VRT) |
| local_data_dir_dsm |  | no |  |  | Directory with raster map of DSMs to import (e.g. VRT) |
| local_data_dir_dtm |  | no |  |  | Directory with raster map of DTMs to import (e.g. VRT) |
| download_dir |  | no | no |  | path of download folder |
| alignment_raster |  | no |  |  | Name of raster map, used for raster alignment (if not given, dem extent and region resolution is used) |
| metadata | string | no | no |  | Path to metadata output file (markdown format) |

## Source map

- `lib_dem/r_dem_import_lib.py`: `setup_parallel_processing@126`, `create_grid_and_tiles_list@145`, `import_dem_from_wcs@240`, `xyz_clip_region_aoi@296`, `get_local_fs_list@323`, `import_local_fs_data@340`, `import_local_data@412`, `get_local_file_names@546`
- `lib_dem/r_dem_import_metadata_lib.py`: `get_download_urls_and_names@20`
- `r.dem.wcs.worker/r.dem.wcs.worker.py`: `cleanup@113`, `main@125`
- `r.dsm.import.be/r.dsm.import.be.py`: `cleanup@115`, `main@131`
- `r.dsm.import.bw/r.dsm.import.bw.py`: `skip_extra_tiles@104`, `cleanup@148`, `main@163`
- `r.dsm.import.by/r.dsm.import.by.py`: `cleanup@113`, `main@127`
- `r.dsm.import.hb/r.dsm.import.hb.py`: `cleanup@126`, `main@141`
- `r.dsm.import.he/r.dsm.import.he.py`: `cleanup@108`, `main@121`
- `r.dsm.import.ni/r.dsm.import.ni.py`: `cleanup@105`, `main@119`
- `r.dsm.import.sn/r.dsm.import.sn.py`: `cleanup@107`, `main@120`
- `r.dsm.import.st/r.dsm.import.st.py`: `cleanup@126`, `main@140`
- `r.dsm.import.th/r.dsm.import.th.py`: `cleanup@109`, `main@122`
- `r.dsm.import/r.dsm.import.py`: `cleanup@168`, `get_addon_name@176`, `main@181`
- `r.dtm.import.bb/r.dtm.import.bb.py`: `cleanup@115`, `main@131`
- `r.dtm.import.be/r.dtm.import.be.py`: `cleanup@115`, `main@131`
- `r.dtm.import.bw/r.dtm.import.bw.py`: `cleanup@128`, `main@142`
- `r.dtm.import.by/r.dtm.import.by.py`: `cleanup@113`, `main@127`
- `r.dtm.import.hb/r.dtm.import.hb.py`: `cleanup@123`, `main@138`
- `r.dtm.import.he/r.dtm.import.he.py`: `cleanup@107`, `main@120`
- `r.dtm.import.hh/r.dtm.import.hh.py`: `cleanup@106`, `main@121`
- `r.dtm.import.mv/r.dtm.import.mv.py`: `cleanup@116`, `main@133`
- `r.dtm.import.ni/r.dtm.import.ni.py`: `cleanup@105`, `main@119`
- `r.dtm.import.nw/r.dtm.import.nw.py`: `cleanup@108`, `main@121`
- `r.dtm.import.rp/r.dtm.import.rp.py`: `cleanup@106`, `main@121`
- `r.dtm.import.sh/r.dtm.import.sh.py`: `cleanup@113`, `main@128`
- `r.dtm.import.sl/r.dtm.import.sl.py`: `cleanup@105`, `main@118`
- `r.dtm.import.sn/r.dtm.import.sn.py`: `cleanup@108`, `main@121`
- `r.dtm.import.st/r.dtm.import.st.py`: `cleanup@126`, `main@140`
- `r.dtm.import.th/r.dtm.import.th.py`: `cleanup@118`, `main@131`
- `r.dtm.import/r.dtm.import.py`: `cleanup@165`, `get_addon_name@173`, `main@178`
- `r.idsm.import.bb/r.idsm.import.bb.py`: `cleanup@111`, `main@124`
- `r.idsm.import.hh/r.idsm.import.hh.py`: `cleanup@106`, `main@121`
- `r.idsm.import.mv/r.idsm.import.mv.py`: `cleanup@120`, `main@136`
- `r.idsm.import.nw/r.idsm.import.nw.py`: `cleanup@107`, `main@120`
- `r.idsm.import.rp/r.idsm.import.rp.py`: `cleanup@109`, `main@123`
- `r.idsm.import.sh/r.idsm.import.sh.py`: `cleanup@106`, `main@121`
- `r.idsm.import/r.idsm.import.py`: `cleanup@155`, `get_addon_name@163`, `main@168`
- `r.ndsm.import.nw/r.ndsm.import.nw.py`: `cleanup@110`, `main@123`
- `r.ndsm.import/r.ndsm.import.py`: `cleanup@177`, `compute_ndsm@186`, `check_completeness_of_ndsm@213`, `get_addon_name@251`, `main@256`

