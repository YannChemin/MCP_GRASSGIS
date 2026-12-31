# r.random.walk

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.random.walk`
> **Language**: make, python. Entry point: `r.random.walk.py`.
> **Status**: local source; not necessarily published online.

Performs a 2D random walk inside the computational region and returns the resulting walk.

## Interface (from parser directives / C definitions)

Flags:

- `-avoid` Perform a self-avoiding random walk
- `-seed` Generate random seed (result is non-deterministic).
- `-tpath` Each walker starts from the same point.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| steps | integer | no | no | 100000 | How many steps to take during walk. |
| directions | string | no | no | 4 | How many directions should be used during walk. |
| seed | integer | no | no |  | Seed for random number generator |
| nwalkers | integer | no | no | 1 | Number of walkers. |

## Source map

- `r.random.walk.py`: `cleanup@105`, `take_step@121`, `cell_visited@177`, `walker_is_stuck@189`, `find_new_path@199`, `avoid_boundary@225`, `random_walk@253`, `starting_position@332`, `out_of_bounds@344`, `run_parallel@354`, `get_chunks@382`, `main@388`

## Documentation found in the project

<!-- source: r.random.walk.html -->

## DESCRIPTION

The *r.random.walk* module generates a 2D random walk across the current computational region. The module provides control of the number of steps and directions (4 or 8) a walker can take and allows the walker's behavior to be set to be self-avoiding (Madras et al., 1996) or allow revisits. The output displays the frequency the walker visited each cell or the average frequency. The module can run multiple walks in parallel. It either samples the same starting location for each walk or generates a unique starting position for each walker.

## EXAMPLE

Using the North Carolina full sample dataset:

<div class="code">

    # set computational region
    g.region raster=elevation -p

    # calculate smoothed random walk from a single starting locations.
    r.random.walk -at output=random_walk_smooth_paths directions=8 steps=100000 memory=1800 seed=1 nprocs=6 nwalkers=100

</div>

<img src="r_random_walk_example.png" data-border="0" width="600" />  
Smoothed random walk (Single Starting Location)

<div class="code">

    # calculate smoothed random walk from a multiple starting locations.
    r.random.walk -as output=random_walk_smooth directions=8 steps=100000 memory=1800 nprocs=6 nwalkers=100

</div>

<img src="r_random_walk_example_2.png" data-border="0" width="600" />  
Smoothed random walk (Multiple Starting Locations)

## SEE ALSO

[r.surf.fractal](https://grass.osgeo.org/grass-stable/manuals/r.surf.fractal.html), [r.surf.random](https://grass.osgeo.org/grass-stable/manuals/r.surf.random.html)

## AUTHOR

Corey T. White, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.random.walk.md -->

## DESCRIPTION

The *r.random.walk* module generates a 2D random walk across the current
computational region. The module provides control of the number of steps
and directions (4 or 8) a walker can take and allows the walker's
behavior to be set to be self-avoiding (Madras et al., 1996) or allow
revisits. The output displays the frequency the walker visited each cell
or the average frequency. The module can run multiple walks in parallel.
It either samples the same starting location for each walk or generates
a unique starting position for each walker.

## EXAMPLE

Using the North Carolina full sample dataset:

```sh
# set computational region
g.region raster=elevation -p

# calculate smoothed random walk from a single starting locations.
r.random.walk -at output=random_walk_smooth_paths directions=8 steps=100000 memory=1800 seed=1 nprocs=6 nwalkers=100
```

![image-alt](r_random_walk_example.png)  
Smoothed random walk (Single Starting Location)

```sh
# calculate smoothed random walk from a multiple starting locations.
r.random.walk -as output=random_walk_smooth directions=8 steps=100000 memory=1800 nprocs=6 nwalkers=100
```

![image-alt](r_random_walk_example_2.png)  
Smoothed random walk (Multiple Starting Locations)

## SEE ALSO

[r.surf.fractal](https://grass.osgeo.org/grass-stable/manuals/r.surf.fractal.html),
[r.surf.random](https://grass.osgeo.org/grass-stable/manuals/r.surf.random.html)

## AUTHOR

Corey T. White, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

