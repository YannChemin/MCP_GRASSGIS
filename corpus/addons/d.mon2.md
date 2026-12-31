# d.mon2

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/display/d.mon2`
> **Language**: make, python. Entry point: `d.mon2.py`.
> **Status**: local source; not necessarily published online.

Starts a graphics display monitor which can be controlled from the command line.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Use the Cario driver to render images
- `-b` output Bourne shell code to set up display
- `-d` output DOS code to set up display

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| width | integer |  |  | 800 | Width for display monitor if not set by GRASS_RENDER_WIDTH |
| height | integer |  |  | 600 | Height for display monitor if not set by GRASS_RENDER_HEIGHT |
| handler | string |  |  | wximgview | Window program to use |
| tempfile | string | no |  |  | Name and location of temp file |
| percent | integer |  |  | 10 | Percentage of CPU time to use |
| color | string |  |  | white | Background color, either a standard GRASS color or R:G:B triplet (separated by colons) |

## Source map

- `d.mon2.py`: `main@76`

## Documentation found in the project

<!-- source: d.mon2.html -->

## DESCRIPTION

This is just a little experiment to see if we can make the ximgview, wximgview, and wxpyimgview programs a bit simpler to start up.

Add this to your `~/.grass.bashrc` file:

<div class="code">

      if [ `echo "$GRASS_VERSION" | cut -f1 -d.` -eq 7 ] ; then
         alias d.mon='eval `d.mon.py -b`'
      fi

</div>

By default the temporary file will be stored in \$MAPSET/.tmp/ and cleared at the end of the session. You can put it somewhere else with the **tempfile** option. For example, when working remotely with PuTTY (ssh without tunnelled X) + Apache:

<div class="code">

       alias d.mon='eval `d.mon.py -b handler=none tempfile=/var/www/grassmap.png`'

</div>

then just hit reload in your web browser whenever a refresh is needed.

## AUTHOR

Hamish Bowman  
Dunedin, New Zealand

<!-- source: d.mon2.md -->

## DESCRIPTION

This is just a little experiment to see if we can make the ximgview,
wximgview, and wxpyimgview programs a bit simpler to start up.

Add this to your `~/.grass.bashrc` file:

```sh
  if [ `echo "$GRASS_VERSION" | cut -f1 -d.` -eq 7 ] ; then
     alias d.mon='eval `d.mon.py -b`'
  fi
```

By default the temporary file will be stored in $MAPSET/.tmp/ and
cleared at the end of the session. You can put it somewhere else with
the **tempfile** option. For example, when working remotely with PuTTY
(ssh without tunnelled X) + Apache:

```sh
   alias d.mon='eval `d.mon.py -b handler=none tempfile=/var/www/grassmap.png`'
```

then just hit reload in your web browser whenever a refresh is needed.

## AUTHOR

Hamish Bowman  
Dunedin, New Zealand

