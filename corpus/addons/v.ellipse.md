# v.ellipse

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.ellipse`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Computes the best-fitting ellipse for given vector data.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| step |  |  |  | 4 | Step size in degrees |

## Source map

- `ellipse.c`: `fitting_ellipse@51`
- `main.c`: `main@27`

## Documentation found in the project

<!-- source: v.ellipse.html -->

## DESCRIPTION

*v.ellipse* computes the best-fitting ellipse for **input** vector map and creates new **output** vector map with ellipse. Input vector data might be 2D points, lines, or areas.

<img src="v_ellipse.png" data-border="1" />  
*Fig: Fitting ellipse created with v.ellipse*

The parameters of ellipse are printed on output if **--verbose** flag is given.

## EXAMPLE

Example of *v.ellipse* created around set of points (using data *points_of_interest*, North Carolina sample data set). Ellipse is is approximated by linestring with point distance 1 degree (**step**).

<div class="code">

    v.ellipse input=points_of_interest output=ellipse step=1

</div>

## REFERENCES

- [Charles F. Van Loan: Using the Ellipse to Fit and Enclose Data Points.](https://www.cs.cornell.edu/cv/OtherPdf/Ellipse.pdf)

## SEE ALSO

*[v.hull](https://grass.osgeo.org/grass-stable/manuals/v.hull.html)*

## AUTHOR

Tereza Fiedlerova, OSGeoREL, Czech Technical University in Prague, Czech Republic

<!-- source: v.ellipse.md -->

## DESCRIPTION

*v.ellipse* computes the best-fitting ellipse for **input** vector map
and creates new **output** vector map with ellipse. Input vector data
might be 2D points, lines, or areas.

![image-alt](v_ellipse.png)  
*Fig: Fitting ellipse created with v.ellipse*

The parameters of ellipse are printed on output if **--verbose** flag is
given.

## EXAMPLE

Example of *v.ellipse* created around set of points (using data
*points\_of\_interest*, North Carolina sample data set). Ellipse is is
approximated by linestring with point distance 1 degree (**step**).

```sh
v.ellipse input=points_of_interest output=ellipse step=1
```

## REFERENCES

- [Charles F. Van Loan: Using the Ellipse to Fit and Enclose Data
    Points.](https://www.cs.cornell.edu/cv/OtherPdf/Ellipse.pdf)

## SEE ALSO

*[v.hull](https://grass.osgeo.org/grass-stable/manuals/v.hull.html)*

## AUTHOR

Tereza Fiedlerova, OSGeoREL, Czech Technical University in Prague, Czech
Republic

