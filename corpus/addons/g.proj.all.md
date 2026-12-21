# g.proj.all

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/general`
> **Language**: make, python. Entry point: `g.proj.all/g.proj.all.py`.
> **Status**: local source; not necessarily published online.

Reprojects raster and vector maps from given location and mapset to current mapset.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Use current region instead of maps bounds
- `-z` 3D vector maps only
- `-o` Allow output files to overwrite existing files

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Location containing input raster map |
| path | string | no |  |  | Path to GRASS database of input location |
| method | string | no |  | nearest | Interpolation method to use |
| resolution | double | no |  |  | Resolution of output raster map |

## Source map

- `g.citation/g.citation.py`: `remove_empty_values_from_dict@112`, `documentation_filename@138`, `remove_non_author_lines@156`, `remove_html_tags@171`, `clean_line_item@180`, `get_datetime_from_documentation@192`, `get_email@216`, `get_orcid@257`, `get_authors_from_documentation@293`, `get_code_urls_from_documentation@383`, `remove_dots_from_module_name@402`, `internal_to_csl_json@408`, `print_using_citeproc@432`, `author_name_to_cff@460`, `print_cff@545`, `print_bibtex@653`, `print_json@706`, `print_pretty_json@718`, `print_csl_json@740`, `print_chicago_footnote@762`, `print_plain@787`, `print_citation@829`, `grass_cff_reference@852`, `citation_for_module@882`, `get_core_modules@913`, `main@925`, `doc_test@1005`
- `g.compare.md5/g.compare.md5.py`: `md5@64`, `checkfile@82`, `checkmd5@100`, `main@133`
- `g.copyall/g.copyall.py`: `main@69`
- `g.download.location/g.download.location.py`: `move_extracted_files@81`, `extract_zip@110`, `extract_tar@137`, `download_end_extract@163`, `is_location_valid@201`, `find_location_in_directory@214`, `location_name_from_url@243`, `main@247`
- `g.isis3mt/g.isis3mt.py`: `main@139`
- `g.proj.all/g.proj.all.py`: `main@92`
- `g.proj.identify/g.proj.identify.py`: `writeEPSGtoPEMANENT@58`, `isPermanent@85`, `grassEpsg@92`, `wkt2standards@114`, `epsg2standards@135`, `main@144`
- `g.projpicker/g.projpicker.py`: `message@100`, `main@104`
- `g.rename.many/g.rename.many.py`: `get_current_mapset@89`, `map_exists@98`, `check_file@150`, `rename_from_file@185`, `main@206`

