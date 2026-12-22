# r.in.wcs.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.in.wcs/r.in.wcs.worker`
> **Language**: make, python. Entry point: `r.in.wcs.worker.py`.
> **Status**: local source; not necessarily published online.

Worker addon of r.in.wcs which imports GetCoverage from a WCS server via requests.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  |  | Service URL (typically http://.../mapserv? ) |
| area |  |  |  |  |  |
| coverageid | string | yes |  |  | Coverage |
| username | string | no | no |  | Username or file with username or environment variable name with username |
| password | string | no | no |  | Password or file with password or environment variable name with password |
| new_mapset | string | yes | no |  | Name of new mapset for parallel processing |
| subset_type | string | yes | no |  | Type for subset settings e.g. "Lat Long" |
| num_retry | integer | no | no | 0 | Maximum number of download retries |
| sort_attr | string | no | no |  | Name of attribute for sorting the granules |
| sort_order | string | no | no |  | Order for sorting the granules. A for ascending, or D for descending |

## Source map

- `r.in.wcs.worker.py`: `cleanup@147`, `main@154`

## Documentation found in the project

<!-- source: r.in.wcs.worker.html -->

## DESCRIPTION

*r.in.wcs.worker* is the worker addon from r.in.wcs which imports GetCoverage from a WCS server vi requests.

## SEE ALSO

*[r.in.wcs](r.in.wcs.html)*

## AUTHOR

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/), Germany

<!-- source: r.in.wcs.worker.md -->

## DESCRIPTION

*r.in.wcs.worker* is the worker addon from r.in.wcs which imports
GetCoverage from a WCS server vi requests.

## SEE ALSO

*[r.in.wcs](r.in.wcs.md)*

## AUTHOR

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/),
Germany

