# m.cdo.download

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/misc/m.cdo.download`
> **Language**: make, python. Entry point: `m.cdo.download.py`.
> **Status**: local source; not necessarily published online.

Downloads data from NCEI's Climate Data Online (CDO) using their v2 API.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Do not include column names in output
- `-j` Print output in JSON
- `-u` Print the request URL and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| fetch | string | yes |  | data | Fetch available metadata or actual data for this specific item |
| datasetid | string |  | yes |  | Dataset ID |
| datacategoryid | string |  | yes |  | Data category ID |
| datatypeid | string |  | yes |  | Data type ID |
| locationcategoryid | string |  | yes |  | Location category ID |
| locationid | string |  | yes |  | Location ID |
| stationid | string |  | yes |  | Station ID |
| startdate | string |  |  |  | Start date in YYYY-MM-DD or date time in YYYY-MM-DDThh:mm:ss (for data only) |
| enddate | string |  |  |  | End date in YYYY-MM-DD or date time in YYYY-MM-DDThh:mm:ss (for data only) |
| extent |  |  | yes |  | Extent in lower-left and upper-right coordinates in degrees |
| units | string |  |  | metric | Units for data (raw for no conversion) |
| includemetadata | string |  |  | false | Include metadata when actually fetching data (slower) |
| sortfield | string |  |  |  | Sort field |
| sortorder | string |  |  | asc | Sort order |
| limit | integer |  |  | 0 | Max number of results (0 for unlimited; can be > 1000) |
| offset | integer |  |  | 1 | 1-based offset for the first result |
| fields | string |  | yes |  | Fields to print |
| indent | integer |  |  | 2 | Indent for JSON format (-1 for single line per record) |

## Source map

- `m.cdo.download.py`: `append_url_params@172`, `fetch_once@176`, `fetch_many@206`, `fetch_all@235`, `find_keys@264`, `print_json@278`, `print_table@296`, `main@308`

## Documentation found in the project

<!-- source: m.cdo.download.html -->

## DESCRIPTION

*m.cdo.download* downloads data from [NCEI's Climate Data Online (CDO)](https://www.ncei.noaa.gov/cdo-web/webservices/v2) using their v2 API.

## NOTES

This module uses [the CDO Web Services v2 API](https://www.ncei.noaa.gov/cdo-web/api/v2/) to download CDO data.

To access the API services, obtain CDO API tokens from [here](https://www.ncei.noaa.gov/cdo-web/token) and define an environment variable `CDO_API_TOKENS`. Use commas to separate multiple tokens. For example, two tokens can be stored as follows:

<div class="code">

    export CDO_API_TOKENS=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa,bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb

</div>

## EXAMPLES

List available datasets:

<div class="code">

    m.cdo.download fetch=datasets

</div>

List available dataset IDs without column names:

<div class="code">

    m.cdo.download -c fetch=datasets fields=id

</div>

List available stations within (47.5204,-122.2047)-(47.6139,-122.1065):

<div class="code">

    m.cdo.download fetch=stations extent=47.5204,-122.2047,47.6139,-122.1065

</div>

List available "precipitation" and "average temperature" data types:

<div class="code">

    m.cdo.download fetch=datatypes field=id,mindate,maxdate,name |
    grep -i "|precipitation\||average temperature"

</div>

List 10 available stations with PRCP and TAVG data starting 2023-01-01:

<div class="code">

    m.cdo.download fetch=stations datatypeid=PRCP,TAVG startdate=2023-01-01 limit=10

</div>

Fetch daily PRCP and TAVG data for a station with mindate ≤ 2023-01-01 and save it into a file:

<div class="code">

    # find dataset IDs for data types PRCP and TAVG; let's use GHCND (Daily Summary)
    m.cdo.download fetch=datasets datatypeid=PRCP,TAVG

    # find the first station ID with mindate ≤ 2023-01-01
    stationid=$(m.cdo.download -c fetch=stations datatypeid=PRCP,TAVG \
        startdate=2023-01-01 fields=id limit=1)

    # fetch actual data and save it to data.txt
    m.cdo.download fetch=data datasetid=GHCND datatypeid=PRCP,TAVG \
        stationid=$stationid startdate=2023-01-01 enddate=2023-10-15 \
        output=data.txt

</div>

Create a point vector map with all stations:

<div class="code">

    # from a latlong location

    # download metadata for all stations
    m.cdo.download stations output=cdo_stations.txt

    # import cdo_stations.txt
    xy=$(awk -F'|' '{
        if (NR == 1) {
            for (i = 1; i <= NF; i++)
                if ($i == "latitude")
                    latind = i
                else if ($i == "longitude")
                    lonind = i
            printf "x=%s y=%s", lonind, latind
            exit
        }
    }' cdo_stations.txt)
    v.in.ascii input=cdo_stations.txt output=cdo_stations skip=1 $xy

    # rename columns
    old_cols=$(db.columns table=cdo_stations exclude=cat)
    new_cols=$(head -1 cdo_stations.txt | sed 's/|/ /g')

    for old_new in $(echo $old_cols $new_cols |
        awk '{
            n = NF / 2
            for (i = 1; i <= n; i++)
                printf "%s,%s\n", $i, $(i + n)
        }'); do
        v.db.renamecolumn map=cdo_stations column=$old_new
    done

</div>

![CDO stations](m_cdo_download_cdo_stations.png)

## SEE ALSO

*[m.tnm.download](m.tnm.download.html)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail%20com), New Mexico State University

<!-- source: m.cdo.download.md -->

## DESCRIPTION

*m.cdo.download* downloads data from [NCEI's Climate Data Online
(CDO)](https://www.ncei.noaa.gov/cdo-web/webservices/v2) using their v2
API.

## NOTES

This module uses [the CDO Web Services v2
API](https://www.ncei.noaa.gov/cdo-web/api/v2/) to download CDO data.

To access the API services, obtain your CDO API token from the
[NCEI CDO Web Services Token Request page](https://www.ncei.noaa.gov/cdo-web/token)
and set it as the `CDO_API_TOKENS` environment variable. If you have multiple
tokens, separate them with commas. For example:

```sh
export CDO_API_TOKENS=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa,bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
```

## EXAMPLES

List available datasets:

```sh
m.cdo.download fetch=datasets
```

List available dataset IDs without column names:

```sh
m.cdo.download -c fetch=datasets fields=id
```

List available stations within (47.5204,-122.2047)-(47.6139,-122.1065):

```sh
m.cdo.download fetch=stations extent=47.5204,-122.2047,47.6139,-122.1065
```

List available "precipitation" and "average temperature" data types:

```sh
m.cdo.download fetch=datatypes field=id,mindate,maxdate,name |
grep -i "|precipitation\||average temperature"
```

List 10 available stations with PRCP and TAVG data starting 2023-01-01:

```sh
m.cdo.download fetch=stations datatypeid=PRCP,TAVG startdate=2023-01-01 limit=10
```

Fetch daily PRCP and TAVG data for a station with mindate ≤ 2023-01-01
and save it into a file:

```sh
# find dataset IDs for data types PRCP and TAVG; let's use GHCND (Daily Summary)
m.cdo.download fetch=datasets datatypeid=PRCP,TAVG

# find the first station ID with mindate ≤ 2023-01-01
stationid=$(m.cdo.download -c fetch=stations datatypeid=PRCP,TAVG \
    startdate=2023-01-01 fields=id limit=1)

# fetch actual data and save it to data.txt
m.cdo.download fetch=data datasetid=GHCND datatypeid=PRCP,TAVG \
    stationid=$stationid startdate=2023-01-01 enddate=2023-10-15 \
    output=data.txt
```

Create a point vector map with all stations:

```sh
# from a latlong location

# download metadata for all stations
m.cdo.download stations output=cdo_stations.txt

# import cdo_stations.txt
xy=$(awk -F'|' '{
    if (NR == 1) {
        for (i = 1; i <= NF; i++)
            if ($i == "latitude")
                latind = i
            else if ($i == "longitude")
                lonind = i
        printf "x=%s y=%s", lonind, latind
        exit
    }
}' cdo_stations.txt)
v.in.ascii input=cdo_stations.txt output=cdo_stations skip=1 $xy

# rename columns
old_cols=$(db.columns table=cdo_stations exclude=cat)
new_cols=$(head -1 cdo_stations.txt | sed 's/|/ /g')

for old_new in $(echo $old_cols $new_cols |
    awk '{
        n = NF / 2
        for (i = 1; i <= n; i++)
            printf "%s,%s\n", $i, $(i + n)
    }'); do
    v.db.renamecolumn map=cdo_stations column=$old_new
done
```

![image-alt](m_cdo_download_cdo_stations.png)

## SEE ALSO

*[m.tnm.download](m.tnm.download.md)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail-com), New Mexico State University

