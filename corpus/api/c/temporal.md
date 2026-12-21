# lib/temporal - `temporal.h`

32 documented prototypes. Header: `$GISBASE/include/grass/temporal.h`.

## tgis_build_topology

```c
int tgis_build_topology(tgisDatasetList *A, char spatial)
```

$GISBASE/include/grass/temporal.h:194

## tgis_build_topology2

```c
int tgis_build_topology2(tgisDatasetList *A, tgisDatasetList *B, char spatial)
```

$GISBASE/include/grass/temporal.h:198

## tgis_create_stds

```c
int tgis_create_stds(char *stds_name, char stds_type, char temporal_type, char *title, char *description, char *semantic_type, char *aggregation_type)
```

$GISBASE/include/grass/temporal.h:206

## tgis_dataset_list_add

```c
void tgis_dataset_list_add(tgisDataset *dataset)
```

$GISBASE/include/grass/temporal.h:189

## tgis_dataset_list_insert

```c
void tgis_dataset_list_insert(tgisDatasetList *list, char *name, char *mapset, char *creator, DateTime *creation_time, char temporal_type, struct TimeStamp *ts, tgisExtent *extent, void *metadata, char dataset_type, char is_stds)
```

$GISBASE/include/grass/temporal.h:183

## tgis_free_dataset_list

```c
void tgis_free_dataset_list(tgisDatasetList *list)
```

$GISBASE/include/grass/temporal.h:179

## tgis_free_map_list

```c
void tgis_free_map_list(tgisMapList *list)
```

Allocated space for tgisMap struct's

$GISBASE/include/grass/temporal.h:71  def: ~/dev/temporal/lib/map_list.c:25

## tgis_get_connection

```c
int tgis_get_connection(dbConnection *connection)
```

$GISBASE/include/grass/temporal.h:13  def: ~/dev/temporal/lib/connect.c:76

## tgis_get_database_name

```c
char *tgis_get_database_name(void)
```

$GISBASE/include/grass/temporal.h:17  def: ~/dev/temporal/lib/connect.c:39

## tgis_get_default_database_name

```c
char *tgis_get_default_database_name(void)
```

$GISBASE/include/grass/temporal.h:15  def: ~/dev/temporal/lib/default_name.c:38

## tgis_get_default_driver_name

```c
const char *tgis_get_default_driver_name(void)
```

$GISBASE/include/grass/temporal.h:14  def: ~/dev/temporal/lib/default_name.c:26

## tgis_get_driver_name

```c
char *tgis_get_driver_name(void)
```

$GISBASE/include/grass/temporal.h:16  def: ~/dev/temporal/lib/connect.c:23

## tgis_get_mapset_database_name

```c
char *tgis_get_mapset_database_name(const char *)
```

$GISBASE/include/grass/temporal.h:19  def: ~/dev/temporal/lib/connect.c:166

## tgis_get_mapset_driver_name

```c
char *tgis_get_mapset_driver_name(const char *)
```

$GISBASE/include/grass/temporal.h:18  def: ~/dev/temporal/lib/connect.c:150

## tgis_get_registered_maps

```c
tgisDatasetList *tgis_get_registered_maps(char *stds_name, char *mapset, char stds_type, char *order, char *where)
```

$GISBASE/include/grass/temporal.h:240

## tgis_get_registered_stds

```c
tgisDatasetList *tgis_get_registered_stds(char *stds_name, char *mapset, char stds_type, char temporal_type, char *order, char *where)
```

$GISBASE/include/grass/temporal.h:246

## tgis_get_stds_info

```c
tgisDataset *tgis_get_stds_info(char *stds_name, char *mapset, char stds_type)
```

$GISBASE/include/grass/temporal.h:252

## tgis_init_dataset_list

```c
void tgis_init_dataset_list(tgisDatasetList *list)
```

$GISBASE/include/grass/temporal.h:178

## tgis_init_map_list

```c
void tgis_init_map_list(tgisMapList *list)
```

Allocated space for tgisMap struct's

$GISBASE/include/grass/temporal.h:70  def: ~/dev/temporal/lib/map_list.c:66

## tgis_map_list_add

```c
void tgis_map_list_add(tgisMapList *list, tgisMap *map)
```

$GISBASE/include/grass/temporal.h:78  def: ~/dev/temporal/lib/map_list.c:100

## tgis_map_list_insert

```c
void tgis_map_list_insert(tgisMapList *list, char *name, char *mapset, struct TimeStamp *ts)
```

Allocated space for tgisMap struct's

$GISBASE/include/grass/temporal.h:75  def: ~/dev/temporal/lib/map_list.c:130

## tgis_modify_stds

```c
int tgis_modify_stds(char *stds_name, char stds_type, char *title, char *description, char *semantic_type, char *aggregation_type)
```

$GISBASE/include/grass/temporal.h:211

## tgis_new_dataset_list

```c
tgisDatasetList *tgis_new_dataset_list(void)
```

$GISBASE/include/grass/temporal.h:180

## tgis_new_map_list

```c
tgisMapList *tgis_new_map_list(void)
```

Allocated space for tgisMap struct's

$GISBASE/include/grass/temporal.h:72  def: ~/dev/temporal/lib/map_list.c:51

## tgis_register_map

```c
int tgis_register_map(tgisMap *map, char map_type, char *stds_name)
```

$GISBASE/include/grass/temporal.h:225

## tgis_register_maps

```c
int tgis_register_maps(tgisMapList *list, char map_type, char *stds_name)
```

$GISBASE/include/grass/temporal.h:233

## tgis_remove_stds

```c
int tgis_remove_stds(char *stds_name, char stds_type, char remove_maps)
```

$GISBASE/include/grass/temporal.h:217

## tgis_set_connection

```c
int tgis_set_connection(dbConnection *connection)
```

$GISBASE/include/grass/temporal.h:12  def: ~/dev/temporal/lib/connect.c:58

## tgis_set_default_connection

```c
int tgis_set_default_connection(void)
```

$GISBASE/include/grass/temporal.h:20  def: ~/dev/temporal/lib/default_name.c:53

## tgis_unregister_map

```c
int tgis_unregister_map(tgisMap *map, char map_type, char *stds_name)
```

$GISBASE/include/grass/temporal.h:229

## tgis_unregister_maps

```c
int tgis_unregister_maps(tgisMapList *list, char map_type, char *stds_name)
```

$GISBASE/include/grass/temporal.h:237

## tgis_update_stds

```c
int tgis_update_stds(char *stds_name, char stds_type)
```

$GISBASE/include/grass/temporal.h:220

