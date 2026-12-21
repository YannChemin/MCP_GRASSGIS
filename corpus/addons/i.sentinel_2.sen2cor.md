# i.sentinel_2.sen2cor

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_2`
> **Language**: make, python. Entry point: `i.sentinel_2.sen2cor/i.sentinel_2.sen2cor.py`.
> **Status**: local source; also in grass-addons (online).

Runs atmospheric correction on a single Sentinel-2 L1C scene using sen2cor.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Remove input folder after successful completion

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_file |  | yes |  |  | Path to Sentinel-2 L1C dataset in .SAFE format |
| output_dir | string | yes |  |  | Output directory |
| sen2cor_path | string | yes |  |  | E.g. /home/user/sen2cor |
| aerosol_type | string | no |  | rural | Aerosol model to use |
| season | string | no |  | auto | Mid_latitude season |
| ozone_content | integer | no |  | 0 | Use 0 to get best approximation from L1C metadata |

## Source map

- `i.sentinel_2.autotraining/i.sentinel_2.autotraining.py`: `cleanup@154`, `test_percentage@169`, `get_percentile@178`, `get_or_string@194`, `main@199`
- `i.sentinel_2.ndvidiff/i.sentinel_2.ndvidiff.py`: `cleanup@174`, `main@189`
- `i.sentinel_2.parallel.index/i.sentinel_2.parallel.index.py`: `cleanup@94`, `main@103`
- `i.sentinel_2.sen2cor/i.sentinel_2.sen2cor.py`: `cleanup@111`, `main@139`

