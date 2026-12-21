<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.signature.copy*** - Copies signature file from a group/subgroup to another group/subgroup.

## KEYWORDS

[imagery](imagery.html), [map management](topic_map_management.html), [copy](keywords.html#copy), [signature](keywords.html#signature), [group](keywords.html#group)

## SYNOPSIS

<div id="name">

**i.signature.copy**  

</div>

**i.signature.copy --help**  

<div id="synopsis">

**i.signature.copy** **igroup**=*name* **isubgroup**=*name* **isignature**=*string* **ogroup**=*string* **osubgroup**=*string* \[**osignature**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**igroup**=*name* **\[required\]**  
Input group for signature file to copy

**isubgroup**=*name* **\[required\]**  
Input subgroup for signature file to copy

**isignature**=*string* **\[required\]**  
Input signature file

The name of the input signature file to copy

**ogroup**=*string* **\[required\]**  
Output group where copy the signature file

**osubgroup**=*string* **\[required\]**  
Output subgroup where copy the signature file

**osignature**=*string*  
Output signature file

The name of the output signature file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.signature.copy* copies a signature file from a group/subgroup to another group/subgroup.

## <span id="example">EXAMPLE</span>

<div class="code">

    i.signature.copy igroup=name isubgroup=subname isignature=test ogroup=name2 osubgroup=subname2

</div>

## AUTHOR

Luca Delucchi

## SOURCE CODE

Available at: [i.signature.copy source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.signature.copy) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.signature.copy))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
