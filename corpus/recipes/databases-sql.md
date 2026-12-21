# Databases and SQL: db.* drivers, SQLite maps, PostGIS via OGR, join patterns

Attribute plumbing: the `db.*` family, the SQLite file layout of a mapset, table
exchange (`db.in.ogr`/`db.out.ogr`), credentials for server DBs, and the
raster→table→vector join patterns that carry most production workflows. All
signatures verified on 8.6.0dev — including an important local surprise about
drivers (see Pitfalls).

## Know your connection

```bash
db.connect -p                      # current mapset's connection
db.connect -p format=json
db.connect driver=sqlite           # default per-mapset SQLite database
```

Default database in 8.x: `$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db`
(a per-mapset file — this is why attribute tables follow mapsets, not projects).
Each vector's attribute table is bound to a *layer link* (`v.db.connect -p`).

## SQL in, SQL out

```bash
db.execute sql="UPDATE parcels SET area_ha = st_area * 0.0001 WHERE area_ha IS NULL"
db.execute input=cleanup.sql                  # multiline / many statements
db.execute -i input=best_effort.sql            # ignore errors, continue

db.select sql="SELECT cat, name, area_ha FROM parcels WHERE area_ha > 1 ORDER BY 3 DESC"
db.select table=parcels format=csv separator=comma output=parcels.csv
db.select table=parcels format=json output=parcels.json     # robust for scripts
```

SQLite dialect is what you get by default: `strftime('%Y', date)`, `ABS()`,
`CAST(x AS REAL)` — no `to_char`, no `ST_*` (geometry lives in GRASS, not the table,
for the sqlite driver).

## Table exchange and server databases

```bash
# CSV/DBF/SQLite/GPKG-style side tables in and out (formats: CSV,DBF,GML,MySQL,PostgreSQL,SQLite)
db.in.ogr  input=yield_csv_dir db_table=yields output=yields key=cat
db.out.ogr input=parcels output=parcels_backup format=SQLite

# Join external table onto an existing vector's table:
v.db.join map=parcels column=parcel_id other_table=yields other_column=parcel_id \
          subset_columns=yield_tha,crop

# Server DB credentials (persisted in ~/.grass8/dblogin; never inline in commands
# that end up in shell history or cron logs):
db.login driver=pg database="host=db.example.org dbname=gis" user=reader
db.login -p driver=pg database="host=db.example.org dbname=gis"   # shows stored config
```

**Local driver situation (verified `--help`)**: this build lists `dbf,odbc,ogr,sqlite`
for `db.connect`/`db.execute`/`db.select`/`db.login` — the native `pg` driver is not
in the option list. Workaround that works everywhere: access PostgreSQL/PostGIS
through the **ogr** driver (`db.in.ogr input="PG:dbname=gis host=..."`) or simply use
`v.out.ogr format=PostgreSQL` / `v.in.ogr input="PG:..."` at the vector level.

## The join patterns that actually carry work

```bash
# A) attribute -> raster (zonal id per cell)
v.to.rast input=catchments output=basin_id use=attr attribute_column=cat_ type=area

# B) raster stats -> vector table (the classic one-to-many summarise)
v.rast.stats map=catchments raster=ndvi column_prefix=ndvi method=average,stddev
v.rast.stats -c map=catchments raster=lst column_prefix=lst method=average,stddev

# C) foreign key merge of two tables into one feature table
db.execute sql="ALTER TABLE catchments ADD COLUMN yield_tha DOUBLE PRECISION"
db.execute sql="UPDATE catchments SET yield_tha = (SELECT y.mean FROM yields y
                    WHERE y.zone_id = catchments.cat_)"
# or the dictionary-style join (adds many columns at once):
v.db.join map=catchments column=cat_ other_table=yields other_column=zone_id
```

Round trip to pandas and back (the modern pattern):

```bash
db.out.ogr input=catchments output=/tmp/catch.csv format=CSV
```
```python
import pandas as pd
df = pd.read_csv("/tmp/catch.csv")
df["flag"] = (df["ndvi_average"] < 0.2).astype(int)
df.to_csv("/tmp/flag.csv", index=False)
# back:
import grass.script as gs
gs.run_command("db.in.ogr", input="/tmp/flag.csv", output="flags")   # CSV dir + table
gs.run_command("db.execute", sql="ALTER TABLE catchments ADD COLUMN flag INTEGER")
gs.run_command("db.execute", sql="UPDATE catchments SET flag="
               "(SELECT flag FROM flags WHERE flags.cat_ = catchments.cat_)")
```

## Pitfalls

- **`cat` vs `cat_` vs your own key**: `cat` is GRASS's internal primary key on
  layer 1; imported data carrying a column literally named `cat` collide with it
  (rename on import with `v.in.ogr columns=`/SQL views, or standardise on `cat_`).
- **Tables follow mapsets**: `db.connect` is per-mapset. A `v.rast.stats` run in a
  `--tmp-mapset` writes stats into the throwaway SQLite file — extract to CSV before
  the session ends (see batch-and-automation.md).
- **UNIQUE-ish joins are not enforced** in these tables: `v.db.join` on a
  non-unique `other_column` duplicates feature rows silently. `SELECT COUNT(*)`
  before and after — always.
- **NULL vs '' vs 0 in numeric columns**: CSV round trips coerce; cast explicitly
  (`CAST(col AS REAL)`) and treat empty strings as NULL in pandas
  (`na_values=["", "NULL", "*"]` — `db.select` prints `*` for NULL by default,
  override with `null_value=`).
- **Permissions**: writing PERMANENT's tables needs filesystem write access to
  `PERMANENT/sqlite/` — in shared installs you don't have it; work in your mapset
  and note that `--overwrite` does not grant it either.
- **Quoting**: `db.execute sql="..."` through the shell mangles quotes; use
  `db.execute input=file.sql` or Python `gs.write_command` for anything with
  strings/spaces.

## Sources

- https://grasswiki.osgeo.org/wiki/GRASS_Python_Scripting_Library (GISDBASE/paths + db usage)
- https://grass.osgeo.org/learn/tutorials/content/tutorials/vector_analysis/vector_analysis.html
- /usr/local/grass86/docs/html/db.connect.html, db.execute.html, db.select.html, db.in.ogr.html
- /usr/local/grass86/docs/html/db.out.ogr.html, db.login.html, v.db.join.html, v.to.rast.html
- Local verification: `grass --tmp-project XY --exec <module> --help` (driver options list)
