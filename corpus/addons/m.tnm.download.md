# m.tnm.download

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/misc`
> **Language**: c, make, python. Entry point: `m.tnm.download/m.tnm.download.py`.
> **Status**: local source; not necessarily published online.

Downloads data for specified polygon codes from The National Map (TNM).

## Interface (from parser directives / C definitions)

Flags:

- `-d` List supported datasets and exit
- `-s` List supported states and exit
- `-u` List URLs only without downloading
- `-f` List filenames only without downloading
- `-S` Compare file size for skipping downloads

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dataset | string |  | yes |  | Dataset index, ID, or tag |
| type | string |  |  | state | Polygon type |
| code | string |  | yes |  | Polygon code (state name, USPS code, FIPS code, or HUC number) |
| date_type | string |  |  | published | Date type for search |
| start_date | string |  |  |  | Start date for search in YYYY-MM-DD |
| end_date | string |  |  |  | End date for search in YYYY-MM-DD |

## Source map

- `m.cdo.download/m.cdo.download.py`: `append_url_params@171`, `fetch_once@175`, `fetch_many@205`, `fetch_all@234`, `find_keys@263`, `print_json@277`, `print_table@295`, `main@307`
- `m.crawl.thredds/m.crawl.thredds.py`: `get_authentication@133`, `parse_isotime@164`, `main@188`
- `m.csv.clean/m.csv.clean.py`: `collapse_whitespace@109`, `minimize_whitespace@120`, `reformat_date@131`, `main@147`
- `m.gcp.filter/main.c`: `update_max@53`, `diagonal@70`, `compute_transformation@76`, `filter@132`, `main@231`
- `m.printws/m.printws.py`: `cleanthisandthat@250`, `cleanup@270`, `upsizeifnecessary@281`, `htmldecode@294`, `processlayer@302`, `processoverlay@328`, `processlayers@352`, `processoverlays@365`, `readworkspace@377`, `converttommfrom@405`, `getpagemargins@411`, `getpagedata@433`, `getpagesizes@448`, `dictodots@456`, `dictomm@465`, `getmaxframeindots@474`, `getmapUL@483`, `getmapsizes@500`, `getmapframeindots@517`, `render@552`, `getfontbypattern@573`, `decodetextmacros@604`, `decdeg2dms@612`, `main@628`
- `m.prism.download/m.prism.download.py`: `fetch_nonyear_dirs@127`, `fetch_nonyear_dataset_list@148`, `fetch_dirs@159`, `fetch_dataset_list@181`, `show_datasets@202`, `parse_dates@209`, `retrieve_path@273`, `retrieve_data@312`, `main@341`
- `m.tnm.download/m.tnm.download.py`: `show_datasets@166`, `show_states@174`, `query_datasets@180`, `download_file@198`, `main@226`

