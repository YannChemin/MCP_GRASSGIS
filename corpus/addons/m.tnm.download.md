# m.tnm.download

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/misc/m.tnm.download`
> **Language**: make, python. Entry point: `m.tnm.download.py`.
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

- `m.tnm.download.py`: `show_datasets@167`, `show_states@175`, `query_datasets@181`, `download_file@199`, `main@227`

## Documentation found in the project

<!-- source: m.tnm.download.html -->

## DESCRIPTION

*m.tnm.download* downloads data for specified polygon codes from [The National Map (TNM)](https://apps.nationalmap.gov/downloader/).

## NOTES

This module uses [the TNM Access REST APIs](https://apps.nationalmap.gov/tnmaccess/) to download TNM data.

## EXAMPLES

List supported datasets and exit:

<div class="code">

    # use indices, IDs, or tags to select datasets, but indices can change between
    # sessions
    m.tnm.download -d

</div>

List supported states and exit:

<div class="code">

    # use FIPS codes, USPS codes, or names to select states for type=state
    m.tnm.download -s

</div>

Download National Elevation Dataset (NED) 1-arcsecond files for Texas:

<div class="code">

    # find the dataset ID
    m.tnm.download -d | grep "NED.* 1 arc-second"
    m.tnm.download dataset=one-arc-second-dem type=state code=TX

</div>

Download National Watershed Boundary Dataset (WBD) files for HUC8 01010001:

<div class="code">

    # find the dataset ID
    m.tnm.download -d | grep WBD
    m.tnm.download dataset=watershed-boundary-dataset type=huc8 code=01010001

</div>

## SEE ALSO

*[m.cdo.download](m.cdo.download.html)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail%20com), New Mexico State University

<!-- source: m.tnm.download.md -->

## DESCRIPTION

*m.tnm.download* downloads data for specified polygon codes from [The
National Map (TNM)](https://apps.nationalmap.gov/downloader/).

## NOTES

This module uses [the TNM Access REST
APIs](https://apps.nationalmap.gov/tnmaccess/) to download TNM data.

## EXAMPLES

List supported datasets and exit:

```sh
# use indices, IDs, or tags to select datasets, but indices can change between
# sessions
m.tnm.download -d
```

List supported states and exit:

```sh
# use FIPS codes, USPS codes, or names to select states for type=state
m.tnm.download -s
```

Download National Elevation Dataset (NED) 1-arcsecond files for Texas:

```sh
# find the dataset ID
m.tnm.download -d | grep "NED.* 1 arc-second"
m.tnm.download dataset=one-arc-second-dem type=state code=TX
```

Download National Watershed Boundary Dataset (WBD) files for HUC8
01010001:

```sh
# find the dataset ID
m.tnm.download -d | grep WBD
m.tnm.download dataset=watershed-boundary-dataset type=huc8 code=01010001
```

## SEE ALSO

*[m.cdo.download](m.cdo.download.md)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail-com), New Mexico State University

