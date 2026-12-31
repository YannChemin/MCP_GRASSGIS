# m.printws

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/misc`
> **Language**: c, make, python. Entry point: `m.printws/m.printws.py`.
> **Status**: local source; not necessarily published online.

Opens a workspace file and creates a map sheet according to its visible contents.

## Interface (from parser directives / C definitions)

Flags:

- `-d` Debug - Leave temp files as is for alternative usage or checkup

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | YES |  |  | Name of workspace file to process |
| dpi | integer |  | no | 150 | DPI for the generated page |
| output |  |  |  |  | Name of output file without extension |
| page | string |  |  | A4landscape | Output map page size |
| format | string |  |  | pdf | Output file format |
| maintitle | string |  |  |  | Main title of map sheet |
| font | string |  |  |  | Font for title above and postscript under the map |
| titlecolor | string |  |  |  | Title text color |
| maintitlesize | integer |  |  |  | Main title font size in layout units |
| subtitle | string |  |  |  | Subtitle text above the map sheet in the middle |
| subtitlesize | integer |  |  |  | Subtitle font size in layout units |
| psunderleft | string |  |  |  | Postscript text under the map sheet on the left |
| psunderright | string |  |  |  | Postscript text under the map sheet on the right |
| psundercentral | string |  |  |  | Postscript text under the map sheet, centered |
| pssize | integer |  |  |  | Postscript text font size in layout units |
| region |  | NO |  |  | Name of region to use - uses workspace displayed area if empty |
| layunits | string |  |  | mm | Unit used for layout specification |
| pagemargin | string |  |  |  | Margins in layout units left,right,top,bottom |
| mapupperleft | string |  |  | -1,-1 | Map frame upper left coordinates - negative means centering |
| mapsize | string |  |  | 1000 | Map frame size in layout units as width,height |
| screendpi | integer |  |  | 100 | The DPI of your monitor |

## Source map

- `m.cdo.download/m.cdo.download.py`: `append_url_params@171`, `fetch_once@175`, `fetch_many@205`, `fetch_all@234`, `find_keys@263`, `print_json@277`, `print_table@295`, `main@307`
- `m.crawl.thredds/m.crawl.thredds.py`: `get_authentication@133`, `parse_isotime@164`, `main@188`
- `m.csv.clean/m.csv.clean.py`: `collapse_whitespace@109`, `minimize_whitespace@120`, `reformat_date@131`, `main@147`
- `m.gcp.filter/main.c`: `update_max@53`, `diagonal@70`, `compute_transformation@76`, `filter@132`, `main@231`
- `m.printws/m.printws.py`: `cleanthisandthat@250`, `cleanup@270`, `upsizeifnecessary@281`, `htmldecode@294`, `processlayer@302`, `processoverlay@328`, `processlayers@352`, `processoverlays@365`, `readworkspace@377`, `converttommfrom@405`, `getpagemargins@411`, `getpagedata@433`, `getpagesizes@448`, `dictodots@456`, `dictomm@465`, `getmaxframeindots@474`, `getmapUL@483`, `getmapsizes@500`, `getmapframeindots@517`, `render@552`, `getfontbypattern@573`, `decodetextmacros@604`, `decdeg2dms@612`, `main@628`
- `m.prism.download/m.prism.download.py`: `fetch_nonyear_dirs@127`, `fetch_nonyear_dataset_list@148`, `fetch_dirs@159`, `fetch_dataset_list@181`, `show_datasets@202`, `parse_dates@209`, `retrieve_path@273`, `retrieve_data@312`, `main@341`
- `m.tnm.download/m.tnm.download.py`: `show_datasets@166`, `show_states@174`, `query_datasets@180`, `download_file@198`, `main@226`

