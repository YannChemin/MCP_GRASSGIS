<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.profile*** - Outputs the raster map layer values lying on user-defined line(s).

## KEYWORDS

[raster](raster.html), [profile](topic_profile.html), [transect](keywords.html#transect)

## SYNOPSIS

<div id="name">

**r.profile**  

</div>

**r.profile --help**  

<div id="synopsis">

**r.profile** \[-**gc**\] **input**=*name* \[**output**=*name*\] \[**coordinates**=*east,north*\[,*east,north*,...\]\] \[**file**=*name*\] \[**lines**=*name*\] \[**layer**=*string*\] \[**cats**=*range*\] \[**where**=*sql_query*\] \[**resolution**=*float*\] \[**null_value**=*string*\] \[**units**=*string*\] **format**=*name* \[**color_format**=*name*\] \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Output easting and northing in first two columns of four column output

**-c**  
Output color values for each profile point (format controlled by color_format option; default is 'triplet' for plain output, 'hex' for JSON)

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
Name of input raster map

**output**=*name*  
Name of file for output (use output=- for stdout)

Default: *-*

**coordinates**=*east,north\[,*east,north*,...\]*  
Profile coordinate pairs

**file**=*name*  
Name of input file containing coordinate pairs

Use instead of the 'coordinates' option. "-" reads from stdin.

**lines**=*name*  
Name of input vector map with profile lines

Each line is profiled separately. Use instead of the 'coordinates' option.

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**resolution**=*float*  
Resolution along profile (default = current region resolution)

**null_value**=*string*  
String representing NULL value

Default: *\**

**units**=*string*  
Units

If units are not specified, current project units are used. Meters are used by default in geographic (latlon) projects.

Options: *meters, kilometers, feet, miles*

**format**=*name* **\[required\]**  
Output format

Options: *plain, csv, json*

Default: *plain*

**plain**: Human readable text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

**color_format**=*name*  
Color format

Color format for output values.

Options: *rgb, hex, hsv, triplet*

**rgb**: output color in RGB format

**hex**: output color in HEX format

**hsv**: output color in HSV format (experimental)

**triplet**: output color in colon-separated RGB format

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *comma*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#output-format" class="toc">OUTPUT FORMAT</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#extraction-of-values-along-profile-defined-by-coordinates-(variant-1)" class="toc">Extraction of values along profile defined by coordinates (variant 1)</a>
  - <a href="#extraction-of-values-along-profile-defined-by-coordinates-(variant-2)" class="toc">Extraction of values along profile defined by coordinates (variant 2)</a>
  - <a href="#extraction-of-values-along-vector-lines" class="toc">Extraction of values along vector lines</a>
  - <a href="#json-output" class="toc">JSON Output</a>
  - <a href="#using-json-output-with-python-for-plotting-data" class="toc">Using JSON output with Python for plotting data</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This program outputs two or four column (with **-g**) data to stdout or an ASCII file. The default two column output consists of cumulative profile length and raster value. The optional four column output consists of easting, northing, cumulative profile length, and raster value. Profile end or "turning" points can be set manually with the **coordinates** argument or taken from lines of a vector map with the **lines** argument. The profile resolution, or distance between profile points, is obtained from the current region resolution, or can be manually set with the **resolution** argument.

The **coordinates** parameter can be set to comma separated geographic coordinates for profile line endpoints. Alternatively the coordinate pairs can be piped from the text file specified by **file** option, or if set to "-", from `stdin`. In these cases the coordinate pairs should be given one comma separated pair per line.

The **lines** parameter takes a vector map and profiles each of its lines separately, with the vertices of a line as its turning points. Every profile starts at distance zero and the category of the line is added as the first output column (`cat` in CSV and JSON output), so that the profiles can be told apart. Lines can be selected by category with **cats** or by attributes with **where**, both referring to **layer**. Points, centroids and boundaries in the vector map are ignored. A feature made of several lines, such as a road split at junctions, gives one profile per line; join the lines first with *v.build.polylines* to get a single continuous profile.

The **resolution** parameter sets the distance between each profile point (resolution). The resolution must be provided in GRASS database units (i.e. decimal degrees for Lat Long databases and meters for UTM). By default *r.profile* uses the resolution of the current GRASS region.

The **null** parameter can optionally be set to change the character string representing null values.

## <span id="output-format">OUTPUT FORMAT</span>

The multi column output from *r.profile* is intended for easy use in other programs. The output can be piped (\|) directly into other programs or saved to a file for later use. Output with geographic coordinates (*-g*) is compatible with *[v.in.ascii](v.in.ascii.html)* and can be piped directly into this program.

<div class="code">

    r.profile -g input=elevation coordinates=... | v.in.ascii output=elevation_profile separator=space

</div>

The 2 column output is compatible with most plotting programs.

The optional RGB output provides the associated GRASS colour value for each profile point.

Option **units** enables to set units of the profile length output. If the units are not specified, current coordinate reference system's units will be used. In case of geographic CRS (latitude/longitude), meters are used as default unit. Finally, the output from *r.info* can be output in JSON by passing the **format=json** option.

## <span id="notes">NOTES</span>

The profile resolution is measured exactly from the supplied end or "turning" point along the profile. The end of a profile segment will be an exact multiple of the profile resolution and will therefore not always match the end point coordinates entered for the segment. This also applies to the vertices of vector lines: a line with vertices closer together than the profile resolution is sampled at each vertex. Simplify such lines, e.g. with *v.generalize*, to get evenly spaced profile points.

To extract the numbers in scripts, following parameters can be used:

<div class="code">

    r.profile input=dgm12.5 coordinates=3570631,5763556 2>/dev/null

</div>

This filters out everything except the numbers.

## <span id="examples">EXAMPLES</span>

### <span id="extraction-of-values-along-profile-defined-by-coordinates-(variant-1)">Extraction of values along profile defined by coordinates (variant 1)</span>

Extract a profile with coordinates (waypoints) provided on the command line (North Carolina data set):

<div class="code">

    g.region raster=elevation -p
    r.profile -g input=elevation output=profile_points.csv \
              coordinates=641712,226095,641546,224138,641546,222048,641049,221186

</div>

This will extract a profile along the track defined by the three coordinate pairs. The output file "profile_points.csv" contains east,north,distance,value (here: elevation).

  

### <span id="extraction-of-values-along-profile-defined-by-coordinates-(variant-2)">Extraction of values along profile defined by coordinates (variant 2)</span>

Coordinate pairs can also be "piped" into *r.profile* (variant 2a):

<div class="code">

    r.profile elevation resolution=1000 file=- << EOF
    641712,226095
    641546,224138
    641546,222048
    641049,221186
    EOF

</div>

Coordinate pairs can also be "piped" into *r.profile* (variant 2b):

<div class="code">

    echo "641712,226095
    641546,224138
    641546,222048
    641049,221186" > coors.txt
    cat coors.txt | r.profile elevation resolution=1000 file=-

</div>

The output is printed into the terminal (unless the *output* parameter is used) and looks as follows:

<div class="code">

    Using resolution: 1000 [meters]
    Output columns:
    Along track dist. [meters], Elevation
    Approx. transect length: 1964.027749 [meters]
     0.000000 84.661507
     1000.000000 98.179062
    Approx. transect length: 2090.000000 [meters]
     1964.027749 83.638138
     2964.027749 89.141029
     3964.027749 78.497757
    Approx. transect length: 995.014070 [meters]
     4054.027749 73.988029

</div>

### <span id="extraction-of-values-along-vector-lines">Extraction of values along vector lines</span>

Lines of a vector map can be used instead of coordinates. Here the profile follows a road segment of the Raleigh dataset, selected by its category (Main Campus Drive). The vertices of the road are turning points of the profile, so where they are closer than the resolution the profile points follow the vertices, and where they are further apart the resolution applies (see NOTES):

<div class="code">

    g.region raster=elevation -p
    r.profile input=elevation lines=roads cats=21903 resolution=100 format=csv

</div>

The first column is the category of the line:

<div class="code">

    cat,distance,value
    21903,0.000000,89.999725
    21903,16.519123,89.482239
    21903,27.771102,88.642357
    ...
    21903,790.810589,109.396729
    21903,890.810589,110.812485
    21903,906.702315,111.440796
    ...

</div>

Profiles along several lines are extracted in one run and told apart by the category. Here transects across the same road are generated with the *[v.transects](https://grass.osgeo.org/grass-stable/manuals/addons/v.transects.html)* addon and profiled every 20 meters:

<div class="code">

    v.extract input=roads cats=21903 output=road
    v.transects input=road output=transects transect_spacing=500 dleft=100 dright=100
    r.profile input=elevation lines=transects resolution=20 format=csv

</div>

<div class="code">

    cat,distance,value
    1,0.000000,97.808243
    1,20.000000,97.098083
    1,40.000000,96.140938
    ...
    4,180.000000,123.778564
    4,200.000000,124.010223

</div>

### <span id="json-output">JSON Output</span>

<div class="code">

    r.profile -g input=elevation coordinates=641712,226095,641546,224138,641546,222048,641049,221186 -c format=json resolution=1000

</div>

The output looks as follows:

<div class="code">

    [
        {
            "easting": 641712,
            "northing": 226095,
            "distance": 0,
            "elevation": 84.661506652832031,
            "red": 113,
            "green": 255,
            "blue": 0
        },
        {
            "easting": 641627.47980925441,
            "northing": 225098.57823319823,
            "distance": 1000.0000000000125,
            "elevation": 98.179061889648438,
            "red": 255,
            "green": 241,
            "blue": 0
        },
        {
            "easting": 641546,
            "northing": 224138,
            "distance": 1964.0277492948007,
            "elevation": 83.638137817382812,
            "red": 100,
            "green": 255,
            "blue": 0
        },
        {
            "easting": 641546,
            "northing": 223138,
            "distance": 2964.0277492948007,
            "elevation": 89.141029357910156,
            "red": 169,
            "green": 255,
            "blue": 0
        },
        {
            "easting": 641546,
            "northing": 222138,
            "distance": 3964.0277492948007,
            "elevation": 78.497756958007812,
            "red": 35,
            "green": 255,
            "blue": 0
        },
        {
            "easting": 641546,
            "northing": 222048,
            "distance": 4054.0277492948007,
            "elevation": 73.988029479980469,
            "red": 0,
            "green": 249,
            "blue": 17
        }
    ]

</div>

### <span id="using-json-output-with-python-for-plotting-data">Using JSON output with Python for plotting data</span>

The JSON output makes for ease of integration with popular python data science libraries. For instance, here is an example of creating a scatterplot of distance vs elevation with color coding.

<div class="code">

    import grass.script as gs
    import pandas as pd
    import matplotlib.pyplot as plt

    # Run r.profile command
    elevation = gs.read_command(
        "r.profile",
        input="elevation",
        coordinates="641712,226095,641546,224138,641546,222048,641049,221186",
        format="json",
        flags="gc"
    )

    # Load the JSON data into a dataframe
    df = pd.read_json(elevation)

    # Convert the RGB color values to hex format for matplotlib
    df["color"] = df.apply(lambda x: "#{:02x}{:02x}{:02x}".format(int(x["red"]), int(x["green"]), int(x["blue"])), axis=1)

    # Create the scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['distance'], df['elevation'], c=df['color'], marker='o')
    plt.title('Profile of Distance vs. Elevation with Color Coding')
    plt.xlabel('Distance (meters)')
    plt.ylabel('Elevation')
    plt.grid(True)
    plt.show()

</div>

## <span id="see-also">SEE ALSO</span>

*[r.transect](r.transect.html), [r.what](r.what.html), [v.build.polylines](v.build.polylines.html), [v.generalize](v.generalize.html), [v.in.ascii](v.in.ascii.html), [v.transects](https://grass.osgeo.org/grass-stable/manuals/addons/v.transects.html), [wxGUI profile tool](wxGUI.html)*

## <span id="author">AUTHOR</span>

[Bob Covill](mailto:bcovill@tekmap.ns.ca)

## SOURCE CODE

Available at: [r.profile source code](https://github.com/OSGeo/grass/tree/main/raster/r.profile) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.profile))

Latest change: Tuesday Nov 03 23:27:01 2026 in commit: 1efc42be2bfef669c1afc2407cbeaee1250fb6c3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
