# grass.temporal.temporal_raster_algebra

See the source under the GRASS Python prefix (`etc/python/grass/temporal/temporal_raster_algebra/`).

class **TemporalRasterAlgebraParser**(pid: 'int | None' = None, run: 'bool' = False, debug: 'bool' = True, spatial: 'bool' = False, register_null: 'bool' = False, dry_run: 'bool' = False, nprocs: 'int' = 1, time_suffix=None) -> 'None'

The temporal raster algebra class

Source: `/usr/local/grass86/etc/python/grass/temporal/temporal_raster_algebra.py:65`

- **p_statement_assign**(self, t) -> 'None' - statement : stds EQUALS expr
- **p_ts_neighbour_operation**(self, t) -> 'None' - expr : stds L_SPAREN number COMMA number R_SPAREN
- **parse**(self, expression, basename=None, overwrite: 'bool' = False) - Parse the algebra expression and run the computation

