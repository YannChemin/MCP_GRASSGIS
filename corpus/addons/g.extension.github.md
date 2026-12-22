# g.extension.github

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/g.extension.github`
> **Language**: make, python, shell. Entry point: `g.extension.github.py`.
> **Status**: local source; not necessarily published online.

Downloads and installs extensions from GRASS Addons repository using g.extension

## Interface (from parser directives / C definitions)

Flags:

- `-s` Install system-wide (may need system administrator rights)
- `-f` Force removal when uninstalling extension (operation=remove)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of toolbox (set of extensions) when -t flag is given |
| operation | string | yes |  | add | Operation to be performed |
| url | string |  |  |  | The official repository is used by default. User can specify a ZIP file, directory or a repository on common hosting services. If not identified, Subversion repository is assumed. See manual for all options. |
| submodule | string |  |  |  | Submodule of Multi-Addon to be installed |
| Branch or commit hash as reference | string | no | no | main | Specific branch or commit hash to fetch addon |

## Source map

- `g.extension.github.py`: `cleanup@125`, `get_module_class@133`, `urlopen_with_auth@154`, `urlretrieve_with_auth@167`, `download_git@181`, `main@205`

## Documentation found in the project

<!-- source: g.extension.github.html -->

## DESCRIPTION

*g.extension.github* downloads and installs, removes or updates extensions (addons) from the official [GRASS GIS Addons repository](https://grass.osgeo.org/grass8/manuals/addons/). It uses *g.extension*. If a commit hash is set as **reference** then the addon downloads the extension from GitHub according to this hash and uses *g.extension* to install it.

## EXAMPLES

### Download and install of a specific version of a GRASS extension

Download and install a specific version of *i.sentinel* (identified via GitHub commit hash) into current GRASS GIS installation:

<div class="code">

    g.extension.github extension=i.sentinel -f reference=aff69a9a0dac8c68ccb877858675d84588b35bd2

</div>

## SEE ALSO

*[g.extension](https://grass.osgeo.org/grass-stable/manuals/g.extension.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: g.extension.github.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*g.extension.github* downloads and installs, removes or updates
extensions (addons) from the official [GRASS GIS Addons
repository](https://grass.osgeo.org/grass8/manuals/addons/). It uses
*g.extension*. If a commit hash is set as **reference** then the addon
downloads the extension from GitHub according to this hash and uses
*g.extension* to install it.

## EXAMPLES

### Download and install of a specific version of a GRASS extension

Download and install a specific version of *i.sentinel* (identified via
GitHub commit hash) into current GRASS GIS installation:

```sh
g.extension.github extension=i.sentinel -f reference=aff69a9a0dac8c68ccb877858675d84588b35bd2
```

## SEE ALSO

*[g.extension](https://grass.osgeo.org/grass-stable/manuals/g.extension.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

