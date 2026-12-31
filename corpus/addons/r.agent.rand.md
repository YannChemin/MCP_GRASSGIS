# r.agent.rand

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.agent/r.agent.rand`
> **Language**: make, python. Entry point: `r.agent.rand.py`.
> **Status**: local source; not necessarily published online.

Agents wander around on the terrain, marking paths to new locations.

## Interface (from parser directives / C definitions)

Flags:

- `-p` Allow overwriting existing output maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| outputmap | string | yes |  |  | Name of step output map |
| costmap | string | yes |  |  | Name of penalty resp. cost raster map (note conversion checkbox) |
| rounds | integer | yes |  | 999 | Number of iterations/rounds to run |
| mark | integer | no |  |  | Mark each step an agent takes |
| maxagents | integer | no |  |  | Maximum amount of agents that may live concurrently (x*y) |
| agentslife | integer | no |  |  | Time to live for an agent |
| agentfreedom | integer | no |  |  | Number of possible directions the ant can take (4 or 8) |

## Source map

- `r.agent.rand.py`: `setmaps@97`, `run@122`, `main@138`

## Documentation found in the project

<!-- source: r.agent.rand.html -->

## DESCRIPTION

This submodule - *r.agent.rand* - is nothing but an example of how the *libagent* library might be used to get a simple setup running.

## NOTES

As the name suggests, *r.agent.rand* lets agents wander around just based on chance. You only need to define a single input map, just some raster map, that will be completely ignored, it is only used to set the frame for the agents to come.

## SEE ALSO

## AUTHOR

Michael Lustenberger inofix.ch

<!-- source: r.agent.rand.md -->

## DESCRIPTION

This submodule - *r.agent.rand* - is nothing but an example of how the
*libagent* library might be used to get a simple setup running.

## NOTES

As the name suggests, *r.agent.rand* lets agents wander around just
based on chance. You only need to define a single input map, just some
raster map, that will be completely ignored, it is only used to set the
frame for the agents to come.

## SEE ALSO

## AUTHOR

Michael Lustenberger inofix.ch

