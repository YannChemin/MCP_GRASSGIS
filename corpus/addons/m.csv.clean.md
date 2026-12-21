# m.csv.clean

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/misc`
> **Language**: c, make, python. Entry point: `m.csv.clean/m.csv.clean.py`.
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

- `m.cdo.download/m.cdo.download.py`: `append_url_params@171`, `fetch_once@175`, `fetch_many@205`, `fetch_all@234`, `find_keys@263`, `print_json@277`, `print_table@295`, `main@307`
- `m.crawl.thredds/m.crawl.thredds.py`: `get_authentication@133`, `parse_isotime@164`, `main@188`
- `m.csv.clean/m.csv.clean.py`: `collapse_whitespace@109`, `minimize_whitespace@120`, `reformat_date@131`, `main@147`
- `m.gcp.filter/main.c`: `update_max@53`, `diagonal@70`, `compute_transformation@76`, `filter@132`, `main@231`
- `m.printws/m.printws.py`: `cleanthisandthat@250`, `cleanup@270`, `upsizeifnecessary@281`, `htmldecode@294`, `processlayer@302`, `processoverlay@328`, `processlayers@352`, `processoverlays@365`, `readworkspace@377`, `converttommfrom@405`, `getpagemargins@411`, `getpagedata@433`, `getpagesizes@448`, `dictodots@456`, `dictomm@465`, `getmaxframeindots@474`, `getmapUL@483`, `getmapsizes@500`, `getmapframeindots@517`, `render@552`, `getfontbypattern@573`, `decodetextmacros@604`, `decdeg2dms@612`, `main@628`
- `m.prism.download/m.prism.download.py`: `fetch_nonyear_dirs@127`, `fetch_nonyear_dataset_list@148`, `fetch_dirs@159`, `fetch_dataset_list@181`, `show_datasets@202`, `parse_dates@209`, `retrieve_path@273`, `retrieve_data@312`, `main@341`
- `m.tnm.download/m.tnm.download.py`: `show_datasets@166`, `show_states@174`, `query_datasets@180`, `download_file@198`, `main@226`

