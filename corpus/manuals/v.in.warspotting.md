<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.warspotting*** - Imports material losses from the WarSpotting API (ukr.warspotting.net) as points.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [network](keywords.html#network)

## SYNOPSIS

<div id="name">

**v.in.warspotting**  

</div>

**v.in.warspotting --help**  

<div id="synopsis">

**v.in.warspotting** \[-**re**\] **output**=*name* \[**belligerent**=*string*\] \[**status**=*string*\] \[**id_start**=*integer*\] \[**start_date**=*string*\] \[**end_date**=*string*\] \[**limit**=*integer*\] \[**user_agent**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Import the last 100 recently lost records instead of recently added ones (mutually exclusive with id_start/start_date)

**-e**  
Extend the computational region to the imported data instead of clipping to it

**--overwrite**  
Allow output files to overwrite existing files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**output**=*name* **\[required\]**  
Name for output point vector map

**belligerent**=*string*  
Belligerent whose losses to import (currently only "russia" is served by the API)

Options: *russia*

Default: *russia*

**status**=*string*  
Only import losses with this status (only usable with id_start or start_date)

Options: *damaged, abandoned, captured, destroyed*

**id_start**=*integer*  
Paginate losses starting at this ID (100 losses per page)

**start_date**=*string*  
Import losses recorded on this date, or first date of a range (format YYYY-MM-DD)

**end_date**=*string*  
Last date of a date range (format YYYY-MM-DD, defaults to start_date)

**limit**=*integer*  
Maximum number of loss records to import (-1 for no limit)

Default: *-1*

**user_agent**=*string*  
User-Agent header sent with API requests (API returns HTTP 520 without one)

Default: *v.in.warspotting (GRASS GIS addon)*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#selecting-records" class="toc">Selecting records</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.warspotting* imports documented material equipment losses of the Russo-Ukrainian war from the [WarSpotting](https://ukr.warspotting.net) public API as a point vector map. Records are fetched over HTTPS, written to an intermediate CSV/[GDAL VRT](https://gdal.org/drivers/vector/vrt.html) pair (coordinates are WGS84), and imported with [v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), which reprojects on the fly if needed.

By default, import is clipped to the current computational region (`extent=region` in *v.import*). Use the **-e** flag to instead extend the region to the imported data's extent.

Only loss records that carry geolocation (the API's `geo` field) can be imported as points; records without coordinates are counted and skipped.

## <span id="selecting-records">Selecting records</span>

One of the following mutually exclusive selection modes applies:

- Default (no other selection option set): the 100 most recently *added* records.
- **-r**: the 100 most recently *lost* records.
- **id_start**: paginate 100 records at a time starting at this loss ID, continuing until a page returns fewer than 100 records or **limit** is reached.
- **start_date** (optionally with **end_date**): paginate all records for each day in the date range.

**status** (`damaged`, `abandoned`, `captured`, `destroyed`) can only be combined with `id_start` or `start_date`, matching the upstream API's restrictions.

## <span id="notes">NOTES</span>

The API is rate-limited to 10 requests per 10 seconds; the module throttles its own requests to stay under that limit, so large `id_start` or date range imports can take a while. The API also requires a `User-Agent` header (**user_agent** option) — without one it returns an HTTP 520 error.

Currently the API only serves losses for `belligerent=russia`.

## <span id="example">EXAMPLE</span>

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

## <span id="see-also">SEE ALSO</span>

*[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

[WarSpotting API documentation](https://ukr.warspotting.net/api/docs/)

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [v.in.warspotting source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/v.in.warspotting) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/v.in.warspotting))

Accessed: Wednesday Dec 02 18:26:19 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
