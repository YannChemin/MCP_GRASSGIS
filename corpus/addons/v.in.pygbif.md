# v.in.pygbif

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.pygbif`
> **Language**: make, python. Entry point: `v.in.pygbif.py`.
> **Status**: local source; not necessarily published online.

Search and import GBIF species distribution data

## Interface (from parser directives / C definitions)

Flags:

- `-b` Do not build topology
- `-r` Do not limit import to current region (works only in lat/lon)
- `-p` Print result from matching taxa names and exit
- `-i` Produce individual map for each taxon
- `-g` Print result from matching taxon names in shell script style and exit
- `-o` Print number of matching occurrences per taxon and exit
- `-t` Print result of taxon matching in table format and exit
- `-n` Do not limit search to records with coordinates
- `-s` Do also import occurrences with spatial issues

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output |  | yes |  |  | Name of resulting vector map with occurrences |
| taxa |  | yes |  |  | Comma separated list of taxon names or keys to fetch data for |
| mask |  | no |  |  | Vector map that delimits region of interest |
| date_from | string | no |  |  | Lower bound of acceptable dates (format: yyyy, yyyy-MM, yyyy-MM-dd, or MM-dd) |
| date_to | string | no |  |  | Upper bound of acceptable dates (format: yyyy, yyyy-MM, yyyy-MM-dd, or MM-dd) |
| basisofrecord | string | no | no | ALL | Accepted basis of records |
| rank | string | yes | no | species | Rank of the taxon to search for |
| recordedby | string |  |  |  | The person who recorded the occurrence. |
| institutioncode | string |  |  |  | An identifier of any form assigned by the source to identify the institution the record belongs to. |
| country | string |  |  |  | The 2-letter country code (as per ISO-3166-1) of the country in which the occurrence was recorded |
| continent | string |  |  |  | The continent in which the occurrence was recorded |

## Source map

- `v.in.pygbif.py`: `set_output_encoding@190`, `main@207`

## Documentation found in the project

<!-- source: v.in.pygbif.html -->

## DESCRIPTION

The module *v.in.pygbif* is a wrapper around the [pygbif](https://pygbif.readthedocs.io/en/latest/index.html) package.  
Thus, *pygbif* is a dependency of v.in.pygbif. pygbif can be installed like this:

<div class="code">

    pip install pygbif [--user]

</div>

Through *pygbif*, the module allows to download data from the Global Biodiversity Information Facility ([GBIF](https://www.gbif.org)) using different search/filter criteria.

Since some of the Darwin Core attribute columns represent SQL key-words, the prefix "g\_" was added to all attribute columns. The names of taxa provided at input to the search are written to the column "g_search".

The point data is downloaded and projected into the current location. By default import is limited to the current computational region in order to avoid possible projection errors, e.g. when projecting global data into UTM locations. However, in lat⁄lon location this limitation can be skiped using the ***-r*** flag.  
Providing a mask automatically overrides the limitation of the search to the current computational region.

Terminology in **v.in.pygbif** is oriented on the *Darwin Core* standard: <https://rs.tdwg.org/dwc>.

Please note that the GBIF Search API has a hard limit of 200,000 occurrences per request. If you want to fetch more records, either subivide your area of interest or split up your search by using different search criteria.  
When a list of taxa is given as input, **v.in.pygbif** issues a search for each taxon individually. Thus, in order to split up a search it is recommended to either use different filters on time or space.

## EXAMPLES

<div class="code">

    # Check matching taxon names and alternatives in GBIF:
    v.in.pygbif taxa="Poa,Plantago" rank=genus  -p

    # Check matching taxon names and alternatives in GBIF and print output in table:
    v.in.pygbif taxa="Poa pratensis,Plantago media,Acer negundo" rank=species -t

    # Get number of occurrences for two geni:
    v.in.pygbif taxa="Poa,Plantago" rank=genus  -o

    # Get number of occurrences for two species:
    v.in.pygbif taxa="Poa pratensis,Plantago media" rank=species  -o

    # Fetch occurrences for two species into a map for each species:
    v.in.pygbif taxa="Poa pratensis,Plantago media" rank=species output=gbif -i

</div>

## SEE ALSO:

[v.in.gbif](v.in.gbif.html)

## REFERENCES

<https://pygbif.readthedocs.io/en/latest/index.html>  
<https://www.gbif.org>  
<https://techdocs.gbif.org/en/openapi>

## AUTHORS

Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo, Norway  
Helmut Kudrnovsky

<!-- source: v.in.pygbif.md -->

## DESCRIPTION

The module *v.in.pygbif* is a wrapper around the
[pygbif](https://pygbif.readthedocs.io/en/latest/index.html) package.  
Thus, *pygbif* is a dependency of v.in.pygbif. pygbif can be installed
like this:

```sh
pip install pygbif [--user]
```

Through *pygbif*, the module allows to download data from the Global
Biodiversity Information Facility ([GBIF](https://www.gbif.org)) using
different search/filter criteria.

Since some of the Darwin Core attribute columns represent SQL key-words,
the prefix "g\_" was added to all attribute columns. The names of taxa
provided at input to the search are written to the column "g\_search".

The point data is downloaded and projected into the current location. By
default import is limited to the current computational region in order
to avoid possible projection errors, e.g. when projecting global data
into UTM locations. However, in lat⁄lon location this limitation can be
skiped using the ***-r*** flag.  
Providing a mask automatically overrides the limitation of the search to
the current computational region.

Terminology in **v.in.pygbif** is oriented on the *Darwin Core*
standard: <https://rs.tdwg.org/dwc>.

Please note that the GBIF Search API has a hard limit of 200,000
occurrences per request. If you want to fetch more records, either
subivide your area of interest or split up your search by using
different search criteria.  
When a list of taxa is given as input, **v.in.pygbif** issues a search
for each taxon individually. Thus, in order to split up a search it is
recommended to either use different filters on time or space.

## EXAMPLES

```sh
# Check matching taxon names and alternatives in GBIF:
v.in.pygbif taxa="Poa,Plantago" rank=genus  -p

# Check matching taxon names and alternatives in GBIF and print output in table:
v.in.pygbif taxa="Poa pratensis,Plantago media,Acer negundo" rank=species -t

# Get number of occurrences for two geni:
v.in.pygbif taxa="Poa,Plantago" rank=genus  -o

# Get number of occurrences for two species:
v.in.pygbif taxa="Poa pratensis,Plantago media" rank=species  -o

# Fetch occurrences for two species into a map for each species:
v.in.pygbif taxa="Poa pratensis,Plantago media" rank=species output=gbif -i

```

## SEE ALSO

[v.in.gbif](v.in.gbif.md)

## REFERENCES

<https://pygbif.readthedocs.io/en/latest/index.html>  
<https://www.gbif.org>  
<https://techdocs.gbif.org/en/openapi>

## AUTHORS

Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo,
Norway  
Helmut Kudrnovsky

