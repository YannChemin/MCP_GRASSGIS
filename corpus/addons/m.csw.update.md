# m.csw.update

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/gui`
> **Language**: make, python. Entry point: `wxpython/wx.metadata/m.csw.update/m.csw.update.py`.
> **Status**: local source; not necessarily published online.

Update catalogue service for the web connections resources candidates.

## Interface (from parser directives / C definitions)

Flags:

- `-a` Print all active (valid and active) CSW connections resources only
- `-i` Print not active CSW connections resources only
- `-v` Print valid CSW connections resources URLs
- `-n` Print not valid CSW connections resources URLs
- `-p` Print all new CSW connections (valid/not valid, active/not active) resources with following format '{Country}, {Governmental level}, {API provider}: {URL}'
- `-s` Print new CSW connections resources summary info
- `-w` Print default spreadsheet file URL
- `-l` Print default local spreadsheet file URL
- `-x` Validate CSW connections resources XML file against XSD schema
- `-c` Remove and print not active CSW connection resources from XML file
- `-k` Remove and print not valid CSW connections resources from XML file

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| spreadsheet |  | no |  | API-cases.ods | Path to spreadsheet file (ODS format) |
| string | string | no | no |  | Spreadsheet file URL |
| xml |  | yes |  | connections_resources.xml | Path to CSW connections resources XML file |
| xsd |  | yes |  | connections_resources.xsd | Path to CSW connections resources validation schema XSD file |
| timeout | integer | yes |  | 10 | Timeout for checking if CSW connections resources URL is active |
| separator | string | no |  | ': ' | Separator inside connections resources item string '{Name}{Separator}{URL}' (print only), use "separator" |
| proxy | string | no | yes |  | Set the proxy with: "http=<value>,ftp=<value>" |
| header | string | no | yes | User-Agent=Mozilla/5.0 | Set the header with: "User-Agent=<value>,Accept=<value>" |

## Source map

- `wxpython/wx.metadata/db.csw.admin/db.csw.admin.py`: `main@393`
- `wxpython/wx.metadata/db.csw.harvest/db.csw.harvest.py`: `harvest@63`, `_get_csw@106`, `main@123`
- `wxpython/wx.metadata/db.csw.run/db.csw.run.py`: `application@93`, `main@152`
- `wxpython/wx.metadata/g.gui.cswbrowser/g.gui.cswbrowser.py`: `main@23`
- `wxpython/wx.metadata/g.gui.metadata/g.gui.metadata.py`: `main@1717`
- `wxpython/wx.metadata/m.csw.update/m.csw.update.py`: `file_path@1209`, `url_path@1224`, `urlopen@1239`, `manage_proxies@1250`, `manage_headers@1263`, `strip_string@1274`, `main@1284`
- `wxpython/wx.metadata/mdlib/cswutil.py`: `get_connections_from_file@22`, `render_template@43`, `prettify_xml@59`, `encodeString@71`, `highlight_xml@75`, `renderXML@90`, `open_url@102`, `normalize_text@108`, `serialize_string@113`
- `wxpython/wx.metadata/mdlib/dependency.py`: `check_dependencies@70`, `check_osmsm_lib@124`, `main@142`
- `wxpython/wx.metadata/mdlib/mdpdftheme.py`: `calc_table_col_widths@343`
- `wxpython/wx.metadata/mdlib/mdutil.py`: `isTableExists@86`, `removeNonAscii@94`, `yesNo@100`, `findBetween@112`, `replaceXMLReservedChar@121`, `pathToMapset@132`, `grassProfileValidator@141`, `isnpireValidator@264`, `get_md_dataidentification_mod_inst@528`, `get_md_metadatamod_inst@628`
- `wxpython/wx.metadata/r.info.iso/r.info.iso.py`: `main@45`
- `wxpython/wx.metadata/t.info.iso/t.info.iso.py`: `main@45`
- `wxpython/wx.metadata/v.info.iso/v.info.iso.py`: `main@45`
- `wxpython/wx.mwprecip/g.gui.mwprecip.py`: `main@1306`
- `wxpython/wx.mwprecip/mw3.py`: `main@1841`
- `wxpython/wx.mwprecip/mw_util.py`: `YesNo@420`, `getFilesInFoldr@427`, `isAttributExist@476`, `isTableExist@487`, `removeLines@498`, `OnSaveAs@506`, `saveDict@525`, `readDict@535`, `randomWord@551`, `isTimeValid@555`, `roundTime@560`
- `wxpython/wx.rdigit/frame.py`: `test@392`
- `wxpython/wx.rdigit/rdigit/dialogs_core.py`: `CreateNewRaster@162`
- `wxpython/wx.stream/gui_modules/rstream.py`: `main@133`
- `wxpython/wx.wms/LoadConfig.py`: `loadConfigFile@23`
- `wxpython/wx.wms/ServerInfoAPIs.py`: `initServerInfoBase@38`, `ifServerNameExists@66`, `addServerInfo@84`, `removeServerInfo@125`, `updateServerInfo@143`, `getAllRows@170`
- `wxpython/wx.wms/WMSMapDisplay.py`: `NewImageFrame@48`
- `wxpython/wx.wms/addserver.py`: `AddServerFrame@832`
- `wxpython/wx.wms/parse.py`: `parsexml@82`, `parsexml2@102`, `isValidResponse@145`, `isServiceException@159`, `populateLayerTree@175`, `test@188`, `dfs@216`, `getAttributeLayers@234`, `dfs1@250`, `parseGrass_Region@311`
- `wxpython/wx.wms/wmsmenu.py`: `DisplayWMSMenu@741`

