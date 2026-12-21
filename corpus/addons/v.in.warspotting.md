# v.in.warspotting

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/v.in.warspotting`
> **Language**: make, python. Entry point: `v.in.warspotting.py`.
> **Status**: local source; not necessarily published online.

Imports material losses from the WarSpotting API (ukr.warspotting.net) as points.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Import the last 100 recently lost records instead of recently added ones (mutually exclusive with id_start/start_date)
- `-e` Extend the computational region to the imported data instead of clipping to it

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| belligerent | string | no |  | russia | Belligerent whose losses to import (currently only "russia" is served by the API) |
| status | string | no |  |  | Only import losses with this status (only usable with id_start or start_date) |
| id_start | integer | no |  |  | Paginate losses starting at this ID (100 losses per page) |
| start_date | string | no |  |  | Import losses recorded on this date, or first date of a range (format YYYY-MM-DD) |
| end_date | string | no |  |  | Last date of a date range (format YYYY-MM-DD, defaults to start_date) |
| limit | integer | no |  | -1 | Maximum number of loss records to import (-1 for no limit) |
| user_agent | string | no |  | v.in.warspotting (GRASS GIS addon) | User-Agent header sent with API requests (API returns HTTP 520 without one) |

## Source map

- `v.in.warspotting.py`: `http_get_json@126`, `fetch_page@143`, `within_limit@148`, `fetch_recent@152`, `fetch_added@157`, `fetch_by_id@162`, `fetch_by_date_range@184`, `parse_date@208`, `collect_records@216`, `write_csv@257`, `write_vrt@295`, `main@330`

## Documentation found in the project

<!-- source: v.in.warspotting.html -->

## DESCRIPTION

*v.in.warspotting* imports documented material equipment losses of the Russo-Ukrainian war from the [WarSpotting](https://ukr.warspotting.net) public API as a point vector map. Records are fetched over HTTPS, written to an intermediate CSV/[GDAL VRT](https://gdal.org/drivers/vector/vrt.html) pair (coordinates are WGS84), and imported with [v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), which reprojects on the fly if needed.

By default, import is clipped to the current computational region (`extent=region` in *v.import*). Use the **-e** flag to instead extend the region to the imported data's extent.

Only loss records that carry geolocation (the API's `geo` field) can be imported as points; records without coordinates are counted and skipped.

## Selecting records

One of the following mutually exclusive selection modes applies:

- Default (no other selection option set): the 100 most recently *added* records.
- **-r**: the 100 most recently *lost* records.
- **id_start**: paginate 100 records at a time starting at this loss ID, continuing until a page returns fewer than 100 records or **limit** is reached.
- **start_date** (optionally with **end_date**): paginate all records for each day in the date range.

**status** (`damaged`, `abandoned`, `captured`, `destroyed`) can only be combined with `id_start` or `start_date`, matching the upstream API's restrictions.

## NOTES

The API is rate-limited to 10 requests per 10 seconds; the module throttles its own requests to stay under that limit, so large `id_start` or date range imports can take a while. The API also requires a `User-Agent` header (**user_agent** option) — without one it returns an HTTP 520 error.

Currently the API only serves losses for `belligerent=russia`.

## EXAMPLE

<div class="code">

    # import the 100 most recently added loss records
    v.in.warspotting output=losses_recent

    # import the 100 most recently lost records
    v.in.warspotting -r output=losses_lost

    # import all captured losses recorded on a given day
    v.in.warspotting start_date=2024-03-31 status=captured output=losses_20240331

    # paginate through the full dataset starting at ID 10000, up to 500 records
    v.in.warspotting id_start=10000 limit=500 output=losses_batch

</div>

## SEE ALSO

*[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

[WarSpotting API documentation](https://ukr.warspotting.net/api/docs/)

## AUTHOR

Yann Chemin

<!-- source: v.in.warspotting.md -->

## DESCRIPTION

*v.in.warspotting* imports documented material equipment losses of the
Russo-Ukrainian war from the [WarSpotting](https://ukr.warspotting.net)
public API as a point vector map. Records are fetched over HTTPS, written
to an intermediate CSV/[GDAL VRT](https://gdal.org/drivers/vector/vrt.html)
pair (coordinates are WGS84), and imported with
[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html),
which reprojects on the fly if needed.

By default, import is clipped to the current computational region
(`extent=region` in *v.import*). Use the **-e** flag to instead extend the
region to the imported data's extent.

Only loss records that carry geolocation (the API's `geo` field) can be
imported as points; records without coordinates are counted and skipped.

## Selecting records

One of the following mutually exclusive selection modes applies:

- Default (no other selection option set): the 100 most recently *added*
  records.
- **-r**: the 100 most recently *lost* records.
- **id_start**: paginate 100 records at a time starting at this loss ID,
  continuing until a page returns fewer than 100 records or **limit** is
  reached.
- **start_date** (optionally with **end_date**): paginate all records for
  each day in the date range.

**status** (`damaged`, `abandoned`, `captured`, `destroyed`) can only be
combined with `id_start` or `start_date`, matching the upstream API's
restrictions.

## NOTES

The API is rate-limited to 10 requests per 10 seconds; the module throttles
its own requests to stay under that limit, so large `id_start` or date
range imports can take a while. The API also requires a `User-Agent`
header (**user_agent** option) — without one it returns an HTTP 520 error.

Currently the API only serves losses for `belligerent=russia`.

## EXAMPLE

```sh
# import the 100 most recently added loss records
v.in.warspotting output=losses_recent

# import the 100 most recently lost records
v.in.warspotting -r output=losses_lost

# import all captured losses recorded on a given day
v.in.warspotting start_date=2024-03-31 status=captured output=losses_20240331

# paginate through the full dataset starting at ID 10000, up to 500 records
v.in.warspotting id_start=10000 limit=500 output=losses_batch
```

## SEE ALSO

*[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html),
[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

[WarSpotting API documentation](https://ukr.warspotting.net/api/docs/)

## AUTHOR

Yann Chemin

