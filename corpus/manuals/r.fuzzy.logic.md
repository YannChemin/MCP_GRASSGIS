<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.fuzzy.logic*** - Performs logical operations on membership images created with r.fuzzy.set or different method. Use families for fuzzy logic.

## KEYWORDS

[raster](raster.html), [fuzzy logic](topic_fuzzy_logic.html)

## SYNOPSIS

<div id="name">

**r.fuzzy.logic**  

</div>

**r.fuzzy.logic --help**  

<div id="synopsis">

**r.fuzzy.logic** **xmap**=*name* \[**ymap**=*name*\] **output**=*name* \[**operator**=*string*\] \[**family**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**xmap**=*name* **\[required\]**  
x operand (membership map)

**ymap**=*name*  
y operand (membership map)

**output**=*name* **\[required\]**  
Resulting map

**operator**=*string*  
Fuzzy logic operation

Options: *AND, OR, NOT, IMP*

Default: *AND*

**family**=*string*  
Fuzzy logic family

Options: *Zadeh, product, drastic, Lukasiewicz, Fodor, Hamacher*

Default: *Zadeh*

</div>

<div class="toc">

#### Table of contents

- <a href="#options" class="toc">OPTIONS</a>
- <a href="#outputs" class="toc">OUTPUTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="options">OPTIONS</span>

**xmap**  
Name of input x membership operand. This map must be of type FCELL with range 0 :1 and may require null values. Otherwise program will print error message and stops.

**ymap**  
Name of input y membership operand. This map must be of type FCELL with range 0 :1 and may require null values. Otherwise program will print error message and stops. This map is required for all operations except **NOT**.

**operator**  
Fuzzy set operators are a generalization of crisp set operators. There is more than one possible generalization of every operator. There are three operations: fuzzy complements, fuzzy intersections, and fuzzy unions. Additional implication operator is also provided.

- fuzzy intersection (**AND**) use T-norm of given family for calculation;
- fuzzy union (**OR**) use T-conorm of given family for calculation;
- fuzzy complement (**NOT**) fuzzy negation usually 1-x;
- fuzzy implication (**IMP**) use residuum of given family if available;

**family**  
T-norms, T-conorms and residuals are a generalization of the two-valued logical conjunction, disjunction and implication used by boolean logic, for fuzzy logic. Because there is more than one possible generalisation of logical operations, *r.fuzzy.logic* provides 6 of the most popular families for fuzzy operations:

- **Zadeh** with minimum (Godel) t-norm and maximum T-conorm;
- **product** with product T-norm and probabilistic sum as T-conorm;
- **drastic** with drastic T-norm and drastic T-conorm;
- **Łukasiewicz** with Łukasiewicz T-norm and bounded sum as a T-conorm;
- **Fodor** with nilpotent minimum as T-norm and nilpotent maximum as T-conorm;
- **Hamacher** (simplified) with Hamacher product as T-norm and Einstein sum as T-conorm;

There is no residuum for drastic and Hamacher families. For more details see [Meyer D, Hornik K (2009)](http://www.jstatsoft.org/v31/i02); [T-norms](https://en.wikipedia.org/wiki/T-norm);

## <span id="outputs">OUTPUTS</span>

**output**  
Map containing the result of two-values operations. Map is always of type FCELL and contains values from 0 (no membership) to 1 (full membership). Values between 0 and 1 indicate partial membership

## <span id="see-also">SEE ALSO</span>

*[r.fuzzy.set](r.fuzzy.set.html), [r.fuzzy.system](r.fuzzy.system.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## <span id="references">REFERENCES</span>

- Jasiewicz, J. (2011). A new GRASS GIS fuzzy inference system for massive data analysis. Computers & Geosciences (37) 1525-1531. DOI <https://doi.org/10.1016/j.cageo.2010.09.008>
- Zadeh, L.A. (1965). "Fuzzy sets". Information and Control 8 (3): 338-353. <https://doi.org/10.1016/S0019-9958(65)90241-X>. ISSN 0019-9958.
- Novák, Vilém (1989). Fuzzy Sets and Their Applications. Bristol: Adam Hilger. ISBN 0-85274-583-4.
- Klir, George J.; Yuan, Bo (1995). Fuzzy sets and fuzzy logic: theory and applications. Upper Saddle River, NJ: Prentice Hall PTR. ISBN 0-13-101171-5.
- Klir, George J.; St Clair, Ute H.; Yuan, Bo (1997). Fuzzy set theory: foundations and applications. Englewood Cliffs, NJ: Prentice Hall. ISBN 0133410587.
- Meyer D, Hornik K (2009a). Generalized and Customizable Sets in R. Journal of Statistical Software, 31(2), 1-27. DOI <https://doi.org/10.18637/jss.v031.i02>
- Meyer D, Hornik K (2009b). sets: Sets, Generalized Sets, and Customizable Sets. R~package version~1.0, URL <https://cran.r-project.org/package=sets>.

## <span id="author">AUTHOR</span>

Jarek Jasiewicz

## SOURCE CODE

Available at: [r.fuzzy.logic source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.fuzzy.logic) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.fuzzy.logic))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
