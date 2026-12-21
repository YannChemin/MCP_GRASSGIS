<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.agent.rand*** - Agents wander around on the terrain, marking paths to new locations.

## KEYWORDS

## SYNOPSIS

<div id="name">

**r.agent.rand**  

</div>

**r.agent.rand --help**  

<div id="synopsis">

**r.agent.rand** \[-**p**\] **outputmap**=*string* **costmap**=*string* **rounds**=*integer* \[**mark**=*integer*\] \[**maxagents**=*integer*\] \[**agentslife**=*integer*\] \[**agentfreedom**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Allow overwriting existing output maps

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

**outputmap**=*string* **\[required\]**  
Name of step output map

**costmap**=*string* **\[required\]**  
Name of penalty resp. cost raster map (note conversion checkbox)

**rounds**=*integer* **\[required\]**  
Number of iterations/rounds to run

Options: *0-999999*

Default: *999*

**mark**=*integer*  
Mark each step an agent takes

Options: *0-\<max integer on system would make sense\>*

**maxagents**=*integer*  
Maximum amount of agents that may live concurrently (x\*y)

Options: *0-\<the bigger the playground, the more space they have\>*

**agentslife**=*integer*  
Time to live for an agent

Options: *0-\<max integer on system would make sense\>*

**agentfreedom**=*integer*  
Number of possible directions the ant can take (4 or 8)

Options: *4, 8*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This submodule - *r.agent.rand* - is nothing but an example of how the *libagent* library might be used to get a simple setup running.

## <span id="notes">NOTES</span>

As the name suggests, *r.agent.rand* lets agents wander around just based on chance. You only need to define a single input map, just some raster map, that will be completely ignored, it is only used to set the frame for the agents to come.

## <span id="see-also">SEE ALSO</span>

## <span id="author">AUTHOR</span>

Michael Lustenberger inofix.ch

## SOURCE CODE

Available at: [r.agent.rand source code](https://github.com/OSGeo/grass-addons/tree/raster/r.agent/r.agent.rand) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.agent/r.agent.rand))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
