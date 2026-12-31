# m.prism.download

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/misc/m.prism.download`
> **Language**: make, python. Entry point: `m.prism.download.py`.
> **Status**: local source; not necessarily published online.

Downloads data from the PRISM Climate Group.

## Interface (from parser directives / C definitions)

Flags:

- `-d` List supported datasets and exit
- `-u` List URLs only without downloading
- `-f` List filenames only without downloading

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dataset | string |  | yes |  | Dataset index or ID |
| start_date | string |  |  |  | Start date for search in YYYY-MM-DD (today for today; first for first date of first data year) |
| end_date | string |  |  |  | End date for search in YYYY-MM-DD (today for today; first for last date of first data year) |

## Source map

- `m.prism.download.py`: `fetch_nonyear_dirs@127`, `fetch_nonyear_dataset_list@148`, `fetch_dirs@159`, `fetch_dataset_list@181`, `show_datasets@202`, `parse_dates@209`, `retrieve_path@273`, `retrieve_data@312`, `main@341`

## Documentation found in the project

<!-- source: m.prism.download.html -->

## DESCRIPTION

*m.prism.download* downloads data from [the PRISM Climate Group](https://prism.oregonstate.edu/).

## NOTES

This module anonymously logs in to [their FTP server](ftp://ftp.prism.oregonstate.edu/) ([HTTPS server](https://ftp.prism.oregonstate.edu/) for easier browsing) and download climate data for a specified time period.

## EXAMPLES

List supported datasets and exit:

<div class="code">

    # use indices or datasets, but indices can change between module versions
    m.prism.download -d

</div>

Download daily precipitation from 2020-01-01 to today:

<div class="code">

    # find the dataset name
    m.prism.download -d | grep "daily" # found daily/ppt

    # just list URLs for now
    m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today -u sep=newline

    # actually download files
    m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today

    # do something with the downloaded files
    for file in $(m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today -f sep=newline); do
        echo $file
        unzip $file
        # more tasks...
    done

</div>

## SEE ALSO

*[m.cdo.download](m.cdo.download.html), [m.tnm.download](m.tnm.download.html)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail%20com), New Mexico State University

<!-- source: m.prism.download.md -->

## DESCRIPTION

*m.prism.download* downloads data from [the PRISM Climate
Group](https://prism.oregonstate.edu/).

## NOTES

This module anonymously logs in to [their FTP
server](ftp://ftp.prism.oregonstate.edu/) ([HTTPS
server](https://ftp.prism.oregonstate.edu/) for easier browsing) and
download climate data for a specified time period.

## EXAMPLES

List supported datasets and exit:

```sh
# use indices or datasets, but indices can change between module versions
m.prism.download -d
```

Download daily precipitation from 2020-01-01 to today:

```sh
# find the dataset name
m.prism.download -d | grep "daily" # found daily/ppt

# just list URLs for now
m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today -u sep=newline

# actually download files
m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today

# do something with the downloaded files
for file in $(m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today -f sep=newline); do
    echo $file
    unzip $file
    # more tasks...
done
```

## SEE ALSO

*[m.cdo.download](m.cdo.download.md),
[m.tnm.download](m.tnm.download.md)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail-com), New Mexico State University

