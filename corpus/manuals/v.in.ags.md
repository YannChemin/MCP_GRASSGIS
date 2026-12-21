<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.ags*** - Imports vector data from an ArcGIS Server feature service.  
Downloads features from an ArcGIS Server REST API endpoint \\

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [ArcGIS Server](keywords.html#ArcGIS%20Server), [REST API](keywords.html#REST%20API), [OGR](keywords.html#OGR)

## SYNOPSIS

<div id="name">

**v.in.ags**  

</div>

**v.in.ags --help**  

<div id="synopsis">

**v.in.ags** \[-**lgo**\] **url**=*string* \[**output**=*name*\] \[**where**=*string*\] \[**fields**=*string*\] \[**extent**=*string*\] \[**bbox_filter**=*string*\] \[**layer**=*integer*\] \[**spatial_rel**=*string*\] \[**order_by**=*string*\] \[**geometry_precision**=*integer*\] \[**max_offset**=*float*\] \[**download_format**=*string*\] \[**outsr**=*string*\] \[**snap**=*float*\] \[**datum_trans**=*integer*\] **format**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List available layers in the service and exit without importing

**-g**  
Skip geometry; import attribute table only

**-o**  
Override projection check (use current project's CRS)

Assume that the dataset has the same CRS as the current project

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

**url**=*string* **\[required\]**  
ArcGIS Server feature layer URL

URL of the ArcGIS Server FeatureServer or MapServer layer \\

**output**=*name*  
Name for output vector map

**where**=*string*  
SQL WHERE clause to filter features

SQL expression used to select a subset of features. \\

Default: *1=1*

**fields**=*string*  
Comma-separated list of fields to retrieve

Attribute fields to include in the output. \\

Default: *\**

**extent**=*string*  
Output vector map extent

Options: *input, region*

**input**: extent of input data

**region**: extent of current computational region

**bbox_filter**=*string*  
Server-side bounding box filter (xmin,ymin,xmax,ymax in WGS84)

Comma-separated bounding box in geographic degrees (EPSG:4326) \\

**layer**=*integer*  
Layer index within the service

Zero-based layer index to use when the URL points to a \\

Default: *0*

**spatial_rel**=*string*  
Spatial relationship used with the bounding box filter

ArcGIS Server spatial relationship constant that controls \\

Options: *esriSpatialRelIntersects, esriSpatialRelContains, esriSpatialRelCrosses, esriSpatialRelEnvelopeIntersects, esriSpatialRelIndexIntersects, esriSpatialRelOverlaps, esriSpatialRelTouches, esriSpatialRelWithin*

Default: *esriSpatialRelIntersects*

**order_by**=*string*  
ORDER BY fields

Comma-separated list of field names (optionally followed \\

**geometry_precision**=*integer*  
Number of decimal places for output coordinates

Limits coordinate precision in the downloaded data. \\

**max_offset**=*float*  
Maximum allowable offset for geometry generalisation

Simplification tolerance in the output spatial reference \\

**download_format**=*string*  
Feature download strategy

How features are fetched. auto and json read the service \\

Options: *auto, pbf, geojson, json*

Default: *auto*

**outsr**=*string*  
Output spatial reference (WKID) to request from the server

ArcGIS outSR well-known ID (e.g. 3358) for the downloaded \\

**snap**=*float*  
Snapping threshold for boundaries (map units)

'-1' for no snap. Use a small positive value to fix invalid \\

Default: *-1*

**datum_trans**=*integer*  
Index number of datum transform parameters

-1 to list available datum transform parameters

Options: *-1-100*

**format**=*name* **\[required\]**  
Output format

Options: *plain, shell, json*

Default: *plain*

**plain**: Human readable text output

**shell**: Shell script style text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#download-strategy" class="toc">Download strategy</a>
  - <a href="#supported-service-types" class="toc">Supported service types</a>
  - <a href="#url-formats" class="toc">URL formats</a>
  - <a href="#inspecting-a-layer-without-importing" class="toc">Inspecting a layer without importing</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#output-format" class="toc">Output format</a>
  - <a href="#attribute-filtering" class="toc">Attribute filtering</a>
  - <a href="#output-extent-and-spatial-filtering" class="toc">Output extent and spatial filtering</a>
  - <a href="#topology-and-snapping" class="toc">Topology and snapping</a>
  - <a href="#field-selection" class="toc">Field selection</a>
  - <a href="#result-ordering" class="toc">Result ordering</a>
  - <a href="#geometry-options" class="toc">Geometry options</a>
  - <a href="#pagination" class="toc">Pagination</a>
  - <a href="#coordinate-reference-system" class="toc">Coordinate reference system</a>
  - <a href="#temporary-files" class="toc">Temporary files</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#list-layers-available-in-a-service" class="toc">List layers available in a service</a>
  - <a href="#import-all-features" class="toc">Import all features</a>
  - <a href="#import-with-an-attribute-filter" class="toc">Import with an attribute filter</a>
  - <a href="#import-with-a-spatial-bounding-box-filter" class="toc">Import with a spatial bounding-box filter</a>
  - <a href="#limit-the-import-to-the-current-region" class="toc">Limit the import to the current region</a>
  - <a href="#fix-polygon-topology-with-snapping" class="toc">Fix polygon topology with snapping</a>
  - <a href="#change-spatial-relationship" class="toc">Change spatial relationship</a>
  - <a href="#import-with-reduced-precision-and-simplified-geometry" class="toc">Import with reduced precision and simplified geometry</a>
  - <a href="#import-selected-fields-in-a-sorted-order" class="toc">Import selected fields in a sorted order</a>
  - <a href="#request-data-already-in-the-project-crs" class="toc">Request data already in the project CRS</a>
  - <a href="#use-the-pbf-fast-path-for-a-large-layer" class="toc">Use the PBF fast path for a large layer</a>
  - <a href="#inspect-a-layer-as-json-without-importing" class="toc">Inspect a layer as JSON without importing</a>
  - <a href="#import-attribute-table-only-(no-geometry)" class="toc">Import attribute table only (no geometry)</a>
  - <a href="#python-scripting-example" class="toc">Python scripting example</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.ags* imports vector features from an **ArcGIS Server (AGS) REST API** feature service or map service layer into a GRASS vector map. The module constructs the query URL automatically and imports through *v.import*, which reprojects the data into the current project CRS.

### <span id="download-strategy">Download strategy</span>

By default (`download_format=auto`), *v.in.ags* builds the `/query` URL and hands it to GDAL's **ESRIJSON** driver via *v.import*. GDAL reads the service directly and scrolls through all pages automatically, so no intermediate file is written. `download_format=json` is equivalent; `download_format=geojson` requests GeoJSON and uses GDAL's **GeoJSON** driver instead.

For large layers, `download_format=pbf` enables a fast path that downloads and decodes **Esri Feature Buffer (PBF)**, a compact binary format, in-process and writes a temporary GeoJSON file for import. If PBF decoding fails at runtime the module retries the affected page with GeoJSON automatically.

### <span id="supported-service-types">Supported service types</span>

Both **FeatureServer** and **MapServer** layer endpoints are supported, provided the layer exposes the `/query` operation. ArcGIS Server 10.3 or later is required for pagination; the `pbf` strategy requires ArcGIS Server 10.6 or ArcGIS Online.

### <span id="url-formats">URL formats</span>

The **url** parameter accepts:

- A layer URL ending with a numeric layer index:  
  `https://host/arcgis/rest/services/Name/FeatureServer/0`
- A service root URL (without a layer index); in this case use the **layer** option to specify which layer to import:  
  `https://host/arcgis/rest/services/Name/FeatureServer`

Use the **-l** flag to print all available layers in a service before importing.

### <span id="inspecting-a-layer-without-importing">Inspecting a layer without importing</span>

If **output** is omitted (and **-l** is not used), *v.in.ags* prints metadata for the resolved layer (id, name, geometry type, feature count, maximum record count, supported transfer formats, and field names) and exits without importing anything. This is useful for inspecting a service before committing to a download.

## <span id="notes">NOTES</span>

### <span id="output-format">Output format</span>

The **format** option controls how text output is printed and applies to the **-l** layer listing and the layer-inspection mode described above:

- `plain` (default): human-readable text.
- `shell`: shell-script style output (`key=value` for layer info, `id|type|name` per line for the layer listing).
- `json`: JSON for downstream parsing.

The **format** option does not affect imports; it is ignored when **output** is given.

### <span id="attribute-filtering">Attribute filtering</span>

The **where** option accepts any SQL expression supported by the ArcGIS Server being queried (SQL-92 subset). Examples:

<div class="code">

    STATE_NAME = 'California'
    POP2020 > 100000
    TYPE IN ('city', 'town') AND AREA_KM2 < 500

</div>

### <span id="output-extent-and-spatial-filtering">Output extent and spatial filtering</span>

The **extent** option matches *v.import*: `input` (default) imports the full input, `region` limits the output to the current computational region. With `extent=region` the region is also converted to a WGS84 bounding box and used as a server-side filter, so only features overlapping the region are downloaded.

The **bbox_filter** option accepts an explicit bounding box `xmin,ymin,xmax,ymax` in geographic degrees (WGS84 / EPSG:4326), applied as a server-side spatial filter before features are downloaded. This significantly reduces transfer size for large layers.

**extent** and **bbox_filter** are mutually exclusive. The relationship between features and the bounding box (either source) is controlled by **spatial_rel** (default: `esriSpatialRelIntersects`).

### <span id="topology-and-snapping">Topology and snapping</span>

Polygon layers served by ArcGIS Server frequently have invalid topology, which can import with **no areas** (the polygons do not appear). Use **snap** (in map units of the downloaded data, that is degrees for the default WGS84 download or **outsr** units otherwise) to snap boundary vertices so areas build. The default `-1` disables snapping. As with *v.import*, start small (for example `snap=1e-6`) and increase only if areas are still missing.

### <span id="field-selection">Field selection</span>

Use **fields** to restrict which attribute columns are retrieved. The default `*` retrieves all fields.

### <span id="result-ordering">Result ordering</span>

**order_by** accepts a comma-separated list of field names optionally followed by `ASC` or `DESC`, for example `STATE_NAME ASC, POP2020 DESC`.

### <span id="geometry-options">Geometry options</span>

Use **geometry_precision** to cap the number of coordinate decimal places returned by the server (reduces transfer size at the cost of spatial accuracy). Use **max_offset** to request server-side geometry generalisation; larger values produce fewer vertices.

The **-g** flag skips geometry entirely and imports the attribute table only.

### <span id="pagination">Pagination</span>

Pagination is automatic. In the default strategy GDAL scrolls through all pages of the service. In the `pbf` strategy *v.in.ags* reads `maxRecordCount` from the service metadata and issues successive `resultOffset`/`resultRecordCount` requests until all matching features have been retrieved; if that service reports `supportsPagination: false`, a warning is issued and only the first page is imported.

### <span id="coordinate-reference-system">Coordinate reference system</span>

By default data is requested from the server in WGS84 (EPSG:4326) and imported with *v.import*, which reprojects it into the current project CRS automatically (and imports directly, without reprojection overhead, when the project is already WGS84).

Use **outsr** to request a different output spatial reference (an ArcGIS `outSR` WKID, for example `3358`). Setting **outsr** to the project's WKID makes the server do the reprojection, so *v.import* imports directly with no client-side transform. The final map is always in the project CRS regardless. **outsr** is ignored by the `pbf` strategy, which always uses EPSG:4326.

As in *v.import*, **datum_trans** selects the datum transform used during reprojection (`-1` lists the available transforms), and the **-o** flag overrides the projection check, assuming the downloaded data already has the project's CRS (pairs well with `outsr=<project WKID>`).

### <span id="temporary-files">Temporary files</span>

Only the `pbf` strategy writes a temporary GeoJSON file (in the system temporary directory, removed automatically on exit). The default strategy streams the service through GDAL and creates no temporary file.

## <span id="examples">EXAMPLES</span>

### <span id="list-layers-available-in-a-service">List layers available in a service</span>

<div class="code">

    v.in.ags -l url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer

</div>

### <span id="import-all-features">Import all features</span>

Data is reprojected into the current project CRS automatically:

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=usa_states

</div>

### <span id="import-with-an-attribute-filter">Import with an attribute filter</span>

Import only Californian counties:

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_Counties_Generalized/FeatureServer/0 \
      output=california_counties \
      where="STATE_NAME = 'California'"

</div>

### <span id="import-with-a-spatial-bounding-box-filter">Import with a spatial bounding-box filter</span>

Import features intersecting a bounding box over the US Pacific Northwest (WGS84 coordinates):

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=pnw_states \
      bbox_filter="-125,42,-116,49"

</div>

### <span id="limit-the-import-to-the-current-region">Limit the import to the current region</span>

`extent=region` filters on the server by the current region and clips the output to it:

<div class="code">

    g.region n=49 s=42 w=-125 e=-116
    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=pnw_states \
      extent=region

</div>

### <span id="fix-polygon-topology-with-snapping">Fix polygon topology with snapping</span>

If imported polygons show no areas, snap boundary vertices:

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=usa_states \
      snap=1e-6

</div>

### <span id="change-spatial-relationship">Change spatial relationship</span>

Import only features **completely within** the bounding box:

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=pnw_states_within \
      bbox_filter="-125,42,-116,49" \
      spatial_rel=esriSpatialRelWithin

</div>

### <span id="import-with-reduced-precision-and-simplified-geometry">Import with reduced precision and simplified geometry</span>

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_Counties_Generalized/FeatureServer/0 \
      output=counties_simplified \
      geometry_precision=4 \
      max_offset=0.001

</div>

### <span id="import-selected-fields-in-a-sorted-order">Import selected fields in a sorted order</span>

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=usa_states_slim \
      fields="STATE_NAME,STATE_ABBR,POP2020" \
      order_by="POP2020 DESC"

</div>

### <span id="request-data-already-in-the-project-crs">Request data already in the project CRS</span>

Ask the server for the project's spatial reference (here NC State Plane, EPSG:3358) so no client-side reprojection is needed:

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=usa_states \
      outsr=3358

</div>

### <span id="use-the-pbf-fast-path-for-a-large-layer">Use the PBF fast path for a large layer</span>

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_Counties_Generalized/FeatureServer/0 \
      output=usa_counties \
      download_format=pbf

</div>

### <span id="inspect-a-layer-as-json-without-importing">Inspect a layer as JSON without importing</span>

<div class="code">

    v.in.ags \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      format=json

</div>

### <span id="import-attribute-table-only-(no-geometry)">Import attribute table only (no geometry)</span>

<div class="code">

    v.in.ags -g \
      url=https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0 \
      output=usa_state_attrs

</div>

### <span id="python-scripting-example">Python scripting example</span>

<div class="code">

    import grass.script as gs

    gs.run_command(
        "v.in.ags",
        url="https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/USA_States_Generalized/FeatureServer/0",
        output="usa_states",
        where="POP2020 > 1000000",
        fields="STATE_NAME,STATE_ABBR,POP2020",
        order_by="POP2020 DESC",
        download_format="auto",
        overwrite=True,
    )

</div>

## <span id="references">REFERENCES</span>

- [ArcGIS REST API – Query (Feature Service)](https://developers.arcgis.com/rest/services-reference/enterprise/query-feature-service-layer-.htm)
- [ArcGIS REST API – Query (Map Service)](https://developers.arcgis.com/rest/services-reference/enterprise/query-map-service-layer-.htm)
- [Esri Feature Buffer (PBF) specification](https://github.com/Esri/arcgis-pbf)
- [OGR GeoJSON driver](https://gdal.org/drivers/vector/geojson.html)
- [OGR ESRI JSON driver](https://gdal.org/drivers/vector/esrijson.html)
- [RFC 7946 – The GeoJSON Format](https://www.rfc-editor.org/rfc/rfc7946)

## <span id="see-also">SEE ALSO</span>

*[v.import](v.import.html), [v.in.ogr](v.in.ogr.html), [v.in.wfs](v.in.wfs.html), [v.proj](v.proj.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [v.in.ags source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.ags) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.ags))

Latest change: Wednesday Jul 08 17:53:57 2026 in commit: 4bd2f5b678db7c31afa05c8adfdb0381e9fb5533

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
