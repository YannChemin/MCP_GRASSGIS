# r.agent.aco

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.agent/r.agent.aco`
> **Language**: make, python. Entry point: `r.agent.aco.py`.
> **Status**: local source; not necessarily published online.

Agents wander around on the terrain, marking paths to new locations.

## Interface (from parser directives / C definitions)

Flags:

- `-p` Allow overwriting existing pheromone maps
- `-s` Produce a sequence of pheromone maps (by appending a number)
- `-c` Overwrite existing cost map (only used with penalty conversion)
- `-a` Auto-convert cost (slope..) to penalty map (using "tobler", see docu)
- `-l` Avoid loops on the way back

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| outputmap | string | yes |  |  | Name of pheromone output map |
| inputmap | string | no |  |  | Name of input pheromone raster map (e.g. from prior run) |
| costmap | string | yes |  |  | Name of penalty resp. cost raster map (note conversion checkbox) |
| sitesmap | string | yes |  |  | Name of sites map, vector data with possible points of origin |
| rounds | integer | yes |  | 999 | Number of iterations/rounds to run |
| outrounds | integer | no |  |  | Produce output after running this number of iterations/rounds |
| targetvisibility | integer | no |  |  | Distance to target from where it might be 'sensed' |
| highcostlimit | integer | no |  |  | Penalty values above this point an ant considers as illegal/bogus when in 'costlymarked' modus |
| lowcostlimit | integer | no |  |  | Penalty values below this point an ant considers as illegal/bogus when in 'costlymarked' modus |
| maxpheromone | integer | no |  |  | Absolute maximum of pheromone intensity a position may have |
| minpheromone | integer | no |  |  | Absolute minimum of pheromone intensity to leave on playground |
| volatilizationtime | integer | no |  |  | Half-life for pheromone to volatize (e.g. =rounds) |
| stepintensity | integer | no |  |  | Pheromone intensity to leave on each step |
| pathintensity | integer | no |  |  | Pheromone intensity to leave on found paths |
| maxants | integer | no |  |  | Maximum amount of ants that may live concurrently (x*y) |
| antslife | integer | no |  |  | Time to live for an ant (e.g. four times points distance) |
| decisionalgorithm | string | yes |  | standard | Algorithm used for walking step |
| evaluateposition | string | yes |  | avoidorforgetloop | Algorithm used for finding and remembering paths |
| agentfreedom | integer | no |  |  | Number of possible directions the ant can take (4 or 8) |
| pheromoneweight | integer | yes |  | 1 | How is the pheromone value (P) weighted when walking (p*P:r*R:c*C) |
| randomnessweight | integer | yes |  | 1 | How is the random value (R) weighted when walking (p*P:r*R:c*C) |
| costweight | integer | yes |  | 0 | How is the penalty value (C) weighted when walking (p*P:r*R:c*C) |

## Source map

- `r.agent.aco.py`: `setmaps@238`, `letantsdance@280`, `main@325`

## Documentation found in the project

<!-- source: r.agent.aco.html -->

## DESCRIPTION

As a first real example of a world there is an ACO-based environment (see [Ant Colony Optimization](https://en.wikipedia.org/wiki/Ant_colony_optimization_algorithms)) available.

The basic concept of such an ACO world, is to take some cost surface and transform it to a penalty layer. Even if the algorithm comes from the realm of insects, it might be adapted to different animal kingdoms. Depending on the type of agent this penalty layer must be reinterpreted: if for example, we want to talk about human agents the penalty layer may be expressed by the walking velocity, e.g. calculated with the algorithm proposed by [Tobler1993](https://web.archive.org/web/20220523095740/http://www.geodyssey.com/papers/tobler93.html). The actors on the playground will wander around on the playground using the time for their paths that correspond with the values in the penalty grid. If they find some attractor, they walk home to the position they originated, marking their way with pheromones. While this pheromone vanishes over time, the following agents are more likely to choose their next steps to a position that smells most.

This first toolset was mainly developed for [Topoi Project A-III-4](https://www.topoi.org/group/a-iii-4-topoi-1/), with some inspirations from previous work conducted at the [Uni Bern](https://www.unibe.ch/) in 2008.

## NOTES

The state of this software is: "first do it".

ACO works best on dynamic maps -- it constantly tries to improve paths...

## EXAMPLE

A fictive use case could look something like this (note: at the moment the in- and output variables with *libold*, are still ascii-files):

<div class="code">

    r.agent.aco outputmap=out.map penaltymap=testpenalty.grid \
      sitesmap=sites.vect rounds=100 outrounds=100 volatilizationtime=5000 \
      antslife=2000 maxants=400 pathintensity=1000000

</div>

For running the total test suite on the libraries, i.e. to run all the tests that are at the end of each python file, use this test collection (for certain tests, the following files must exist though: "elev.grid", and "arch.vect"):

<div class="code">

    user@host:~$ cd /<pathtoaddons>/r.agent/libagent

    user@host:libold$ ./alltests.py

</div>

## TODO

Integrate it directly within grass.

Improve encapsulation of classes.

Find good parameters, or parameter finding strategies for the ACO part. Try to avoid high penalty fields. Think about heuristics too.

Implement other ABM scenarios.

## SEE ALSO

## AUTHOR

Michael Lustenberger inofix.ch

<!-- source: r.agent.aco.md -->

## DESCRIPTION

As a first real example of a world there is an ACO-based environment
(see [Ant Colony
Optimization](https://en.wikipedia.org/wiki/Ant_colony_optimization_algorithms))
available.

The basic concept of such an ACO world, is to take some cost surface and
transform it to a penalty layer. Even if the algorithm comes from the
realm of insects, it might be adapted to different animal kingdoms.
Depending on the type of agent this penalty layer must be reinterpreted:
if for example, we want to talk about human agents the penalty layer may
be expressed by the walking velocity, e.g. calculated with the algorithm
proposed by
[Tobler1993](https://web.archive.org/web/20220523095740/http://www.geodyssey.com/papers/tobler93.html).
The actors on the playground will wander around on the playground using
the time for their paths that correspond with the values in the penalty
grid. If they find some attractor, they walk home to the position they
originated, marking their way with pheromones. While this pheromone
vanishes over time, the following agents are more likely to choose their
next steps to a position that smells most.

This first toolset was mainly developed for [Topoi Project
A-III-4](https://www.topoi.org/group/a-iii-4-topoi-1/), with some
inspirations from previous work conducted at the [Uni
Bern](https://www.unibe.ch/) in 2008.

## NOTES

The state of this software is: "first do it".

ACO works best on dynamic maps -- it constantly tries to improve
paths...

## EXAMPLE

A fictive use case could look something like this (note: at the moment
the in- and output variables with *libold*, are still ascii-files):

```sh
r.agent.aco outputmap=out.map penaltymap=testpenalty.grid \
  sitesmap=sites.vect rounds=100 outrounds=100 volatilizationtime=5000 \
  antslife=2000 maxants=400 pathintensity=1000000
```

For running the total test suite on the libraries, i.e. to run all the
tests that are at the end of each python file, use this test collection
(for certain tests, the following files must exist though: "elev.grid",
and "arch.vect"):

```sh
user@host:~$ cd /<pathtoaddons>/r.agent/libagent

user@host:libold$ ./alltests.py
```

## TODO

Integrate it directly within grass.

Improve encapsulation of classes.

Find good parameters, or parameter finding strategies for the ACO part.
Try to avoid high penalty fields. Think about heuristics too.

Implement other ABM scenarios.

## SEE ALSO

## AUTHOR

Michael Lustenberger inofix.ch

