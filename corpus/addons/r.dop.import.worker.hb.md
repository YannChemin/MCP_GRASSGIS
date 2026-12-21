# r.dop.import.worker.hb

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.dop.import`
> **Language**: make, python. Entry point: `r.dop.import.worker.hb/r.dop.import.worker.hb.py`.
> **Status**: local source; also in grass-addons (online).

Downloads and imports single Digital Orthophotos (DOPs) in Bremen and Bremerhaven

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/keywords.html#raster), import](https://grass.osgeo.org/grass-stable/manuals/keywords.html#import), elevation](https://grass.osgeo.org/grass-stable/manuals/keywords.html#elevation)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Vector map to restrict DOP import to |
| download_dir |  | no | no |  | Path to download folder |
| tile_key |  | yes |  |  | Key of tile-DOP to import |
| tile_url |  | yes |  |  | URL of tile-DOP to import |
| layer_name_cir |  | yes |  |  | Layer name of CIR tile-DOP to import |
| layer_name_rgb |  | yes |  |  | Layer name of RGB tile-DOP to import |
| name | string | yes | no |  | Name for new mapset |
| orig_region |  | yes |  |  | Original region |
| resolution_to_import |  | yes |  |  | Native resolution for downloading DOP tiles from WMS |
| raster_name |  |  |  |  | Name of raster output |
| used_layer_file | string | no |  |  | Path to temporary file to write the used CIR/RGB layer names |

## Source map

- `lib_dop/r_dop_import_lib.py`: `setup_parallel_processing@62`, `rescale_to_1_255@80`, `create_grid_and_tiles_list@115`, `import_dop_from_wms@209`, `keep_data_nw@308`, `keep_data_bb_be@325`, `keep_data_sn@343`, `keep_data_ni@362`, `import_and_reproject@378`, `import_local_data@582`
- `lib_dop/r_dop_import_metadata_lib.py`: `get_download_urls_and_names@20`
- `r.dop.import.bb.be/r.dop.import.bb.be.py`: `cleanup@123`, `main@133`
- `r.dop.import.bw/r.dop.import.bw.py`: `cleanup@122`, `main@132`
- `r.dop.import.by/r.dop.import.by.py`: `cleanup@119`, `main@129`
- `r.dop.import.hb/r.dop.import.hb.py`: `cleanup@123`, `main@133`
- `r.dop.import.he/r.dop.import.he.py`: `cleanup@119`, `main@129`
- `r.dop.import.hh/r.dop.import.hh.py`: `cleanup@125`, `main@135`
- `r.dop.import.mv/r.dop.import.mv.py`: `cleanup@124`, `main@134`
- `r.dop.import.ni/r.dop.import.ni.py`: `cleanup@123`, `main@133`
- `r.dop.import.nw/r.dop.import.nw.py`: `cleanup@131`, `main@141`
- `r.dop.import.rp/r.dop.import.rp.py`: `cleanup@123`, `main@133`
- `r.dop.import.sh/r.dop.import.sh.py`: `cleanup@123`, `main@133`
- `r.dop.import.sl/r.dop.import.sl.py`: `cleanup@119`, `main@129`
- `r.dop.import.sn/r.dop.import.sn.py`: `cleanup@125`, `main@135`
- `r.dop.import.st/r.dop.import.st.py`: `cleanup@123`, `main@133`
- `r.dop.import.th/r.dop.import.th.py`: `cleanup@119`, `main@129`
- `r.dop.import.worker.bb.be/r.dop.import.worker.bb.be.py`: `cleanup@119`, `main@138`
- `r.dop.import.worker.bw/r.dop.import.worker.bw.py`: `cleanup@123`, `main@136`
- `r.dop.import.worker.by/r.dop.import.worker.by.py`: `cleanup@117`, `main@130`
- `r.dop.import.worker.hb/r.dop.import.worker.hb.py`: `cleanup@125`, `main@138`
- `r.dop.import.worker.he/r.dop.import.worker.he.py`: `cleanup@119`, `main@132`
- `r.dop.import.worker.hh/r.dop.import.worker.hh.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.mv/r.dop.import.worker.mv.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.ni/r.dop.import.worker.ni.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.nw/r.dop.import.worker.nw.py`: `cleanup@119`, `main@138`
- `r.dop.import.worker.rp/r.dop.import.worker.rp.py`: `cleanup@122`, `main@141`
- `r.dop.import.worker.sh/r.dop.import.worker.sh.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.sl/r.dop.import.worker.sl.py`: `cleanup@117`, `main@130`
- `r.dop.import.worker.sn/r.dop.import.worker.sn.py`: `cleanup@119`, `main@138`
- `r.dop.import.worker.st/r.dop.import.worker.st.py`: `cleanup@133`, `download_dop_st@158`, `main@224`
- `r.dop.import.worker.th/r.dop.import.worker.th.py`: `cleanup@118`, `main@131`
- `r.dop.import/r.dop.import.py`: `cleanup@161`, `get_addon_name@170`, `main@177`

