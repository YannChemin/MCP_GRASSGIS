<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.measure*** - Measures the lengths and areas of features.

## KEYWORDS

[miscellaneous](miscellaneous.html), [measurement](topic_measurement.html), [distance](keywords.html#distance), [area](keywords.html#area)

## SYNOPSIS

<div id="name">

**m.measure**  

</div>

**m.measure --help**  

<div id="synopsis">

**m.measure** \[-**g**\] **coordinates**=*east,north*\[,*east,north*,...\] \[**units**=*string*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Shell script style \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=shell instead.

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

**coordinates**=*east,north\[,*east,north*,...\]* **\[required\]**  
Coordinates

**units**=*string*  
Units

Default: project map units

Options: *miles, feet, meters, kilometers, acres, hectares*

**format**=*name* **\[required\]**  
Output format

Options: *plain, shell, json*

Default: *plain*

**plain**: Plain text output

**shell**: shell script style output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*m.measure* provides the user with a way to measure the lengths and areas of lines and polygons. Areas can be stated in acres, hectares, square miles, square feet, square meters and square kilometers.

## <span id="examples">EXAMPLES</span>

Distance example in a latitude-longitude coordinate reference system (on great circle, i.e. an orthodrome):

<div class="code">

    Bonn_DE="7.09549,50.73438"
    Philadelphia_US="-75.16379,39.95233"

    m.measure coordinates="$Bonn_DE,$Philadelphia_US" units=kilometers
    Length:  6217.916452 kilometers

</div>

<div align="center" style="margin: 10px">

[<img src="m_measure_distance.png" data-border="0" width="600" height="290" alt="Visualization (with d.geodesic) of m.measure distance example" />  
](m_measure_distance.png) *Visualization (with d.geodesic) of m.measure distance example*

</div>

As an example for the North Carolina sample dataset, here four points describing a square of 1000m side length:

<div class="code">

    m.measure units=meters \
      coordinates=922000,2106000,923000,2106000,923000,2107000,922000,2107000
    Length:  3000.000000 meters
    Area:    1000000.000000 square meters

    # script style output:
    m.measure -g units=hectares \
      coordinates=922000,2106000,923000,2106000,923000,2107000,922000,2107000
    units=meters,square meters
    length=3000.000000
    area=1000000.000000

</div>

## <span id="see-also">SEE ALSO</span>

*[d.geodesic](d.geodesic.html)*

## <span id="authors">AUTHORS</span>

Glynn Clements  
Some updates by Martin Landa, CTU in Prague, Czech Republic  
  
Derived from d.measure by James Westervelt, Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [m.measure source code](https://github.com/OSGeo/grass/tree/main/misc/m.measure) ([history](https://github.com/OSGeo/grass/commits/main/misc/m.measure))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
