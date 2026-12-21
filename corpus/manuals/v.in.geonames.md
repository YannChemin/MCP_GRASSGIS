<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.geonames*** - Imports geonames.org country files into a vector points map.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [gazetteer](keywords.html#gazetteer)

## SYNOPSIS

<div id="name">

**v.in.geonames**  

</div>

**v.in.geonames --help**  

<div id="synopsis">

**v.in.geonames** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**input**=*name* **\[required\]**  
Name of uncompressed geonames file (with .txt extension)

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.geonames* imports Geonames.org country files (Gazetteer data) into a GRASS vector points map. The country files can be downloaded from the [GeoNames Data Dump Server](https://download.geonames.org/export/dump/). Only original files can be processed (unzip compressed file first). These Geonames files are encoded in UTF-8 which is maintained in the GRASS database.

## <span id="notes">NOTES</span>

*v.in.geonames* calls *[v.in.ascii](v.in.ascii.html)* to import data into GRASS.

The current DB connection is used to write the database table (see *[db.connect](db.connect.html)*). If importing into a [DBF database](grass-dbf.html), the original column names longer that 10 characters are shortened to 10 characters to meet the DBF column name restrictions. If this is a problem consider choosing another database driver with *[db.connect](db.connect.html)* (eg. to [SQLite driver](grass-sqlite.html)).

The main 'geoname' table has the following fields

<div class="code">

    geonameid         : integer id of record in geonames database
    name              : name of geographical point (utf8) varchar(200)
    asciiname         : name of geographical point in plain ascii characters, varchar(200)
    alternatenames    : alternatenames, comma separated varchar(4000)
    latitude          : latitude in decimal degrees (wgs84)
    longitude         : longitude in decimal degrees (wgs84)
    feature class     : see https://www.geonames.org/export/codes.html, char(1)
    feature code      : see https://www.geonames.org/export/codes.html, varchar(10)
    country code      : ISO-3166 2-letter country code, 2 characters
    cc2               : alternate country codes, comma separated, ISO-3166 2-letter country code, 60 characters
    admin1 code       : fipscode (subject to change to iso code), isocode for the us and ch, see file admin1Codes.txt for display names of this code; varchar(20)
    admin2 code       : code for the second administrative division, a county in the US, see file admin2Codes.txt; varchar(80)
    admin3 code       : code for third level administrative division, varchar(20)
    admin4 code       : code for fourth level administrative division, varchar(20)
    population        : integer
    elevation         : in meters, integer
    gtopo30           : average elevation of 30'x30' (ca 900mx900m) area in meters, integer
    timezone          : the timezone id (see file https://download.geonames.org/export/dump/timeZones.txt)
    modification date : date of last modification in yyyy-MM-dd format

</div>

## <span id="example">EXAMPLE</span>

Download and import geonames for Czech Republic.

<div class="code">

    wget https://download.geonames.org/export/dump/CZ.zip
    unzip CZ.zip

    v.in.geonames input=CZ.txt output=geonames_cz

</div>

## <span id="references">REFERENCES</span>

- [GeoNames Web site](https://www.geonames.org)
- [GeoNames Data Dump Server](https://download.geonames.org/export/dump/)

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [v.in.ascii](v.in.ascii.html), [v.select](v.select.html)*

## <span id="author">AUTHOR</span>

[Markus Neteler](https://grassbook.org/)

## SOURCE CODE

Available at: [v.in.geonames source code](https://github.com/OSGeo/grass/tree/main/scripts/v.in.geonames) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.in.geonames))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
