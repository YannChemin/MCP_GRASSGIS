# db.csw.admin

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/gui`
> **Language**: make, python. Entry point: `wxpython/wx.metadata/db.csw.admin/db.csw.admin.py`.
> **Status**: local source; not necessarily published online.

CSW database manager

## Interface (from parser directives / C definitions)

Flags:

- `-r` Load records from directory recursively
- `-s` Creates repository tables and indexes
- `-i` Rebuild repository database indexes
- `-o` Optimize repository database
- `-h` Optimize repository database
- `-d` Delete all records without prompting
- `-f` Force confirmation of task
- `-a` Set database according GRASS default and confugure server

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| configure |  | yes |  | /var/www/html/pycsw/default.cfg | path to configure file (default.cfg) |
| load_records |  |  |  |  | Loads metadata records from directory into repository |
| export_records |  |  |  |  | Dump metadata records from repository into directory |
| gen_sitemap |  | NO |  |  | Generate XML Sitemap |
| url_csw |  |  |  |  | Execute a CSW request via HTTP POST: URL of CSW |
| file_xml |  | NO |  |  | Execute a CSW request via HTTP POST: XML FILE |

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

