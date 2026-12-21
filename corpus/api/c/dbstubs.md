# dbstubs - `dbstubs.h`

32 documented prototypes. Header: `$GISBASE/include/grass/dbstubs.h`.

## db__driver_add_column

```c
extern int db__driver_add_column(dbString *, dbColumn *)
```

$GISBASE/include/grass/dbstubs.h:4  def: ~/dev/db/stubs/add_col.c:7

## db__driver_begin_transaction

```c
extern int db__driver_begin_transaction(void)
```

$GISBASE/include/grass/dbstubs.h:33  def: ~/dev/db/stubs/transaction.c:5

## db__driver_bind_update

```c
extern int db__driver_bind_update(dbCursor *)
```

$GISBASE/include/grass/dbstubs.h:5  def: ~/dev/db/stubs/bindupdate.c:10

## db__driver_close_cursor

```c
extern int db__driver_close_cursor(dbCursor *)
```

$GISBASE/include/grass/dbstubs.h:6  def: ~/dev/db/stubs/close_cursor.c:7

## db__driver_close_database

```c
extern int db__driver_close_database(void)
```

$GISBASE/include/grass/dbstubs.h:7  def: ~/dev/db/stubs/closedb.c:4

## db__driver_commit_transaction

```c
extern int db__driver_commit_transaction(void)
```

$GISBASE/include/grass/dbstubs.h:34  def: ~/dev/db/stubs/transaction.c:12

## db__driver_create_database

```c
extern int db__driver_create_database(dbHandle *)
```

$GISBASE/include/grass/dbstubs.h:10  def: ~/dev/db/stubs/createdb.c:4

## db__driver_create_index

```c
extern int db__driver_create_index(dbIndex *)
```

$GISBASE/include/grass/dbstubs.h:8  def: ~/dev/db/stubs/create_index.c:4

## db__driver_create_table

```c
extern int db__driver_create_table(dbTable *)
```

$GISBASE/include/grass/dbstubs.h:9  def: ~/dev/db/stubs/create_table.c:4

## db__driver_delete

```c
extern int db__driver_delete(dbCursor *)
```

$GISBASE/include/grass/dbstubs.h:11  def: ~/dev/db/stubs/delete.c:4

## db__driver_delete_database

```c
extern int db__driver_delete_database(dbHandle *)
```

$GISBASE/include/grass/dbstubs.h:12  def: ~/dev/db/stubs/deletedb.c:4

## db__driver_describe_table

```c
extern int db__driver_describe_table(dbString *, dbTable **)
```

$GISBASE/include/grass/dbstubs.h:13  def: ~/dev/db/stubs/desc_table.c:4

## db__driver_drop_column

```c
extern int db__driver_drop_column(dbString *, dbString *)
```

$GISBASE/include/grass/dbstubs.h:14  def: ~/dev/db/stubs/drop_col.c:4

## db__driver_drop_index

```c
extern int db__driver_drop_index(dbString *)
```

$GISBASE/include/grass/dbstubs.h:15  def: ~/dev/db/stubs/drop_index.c:4

## db__driver_drop_table

```c
extern int db__driver_drop_table(dbString *)
```

$GISBASE/include/grass/dbstubs.h:16  def: ~/dev/db/stubs/drop_table.c:4

## db__driver_execute_immediate

```c
extern int db__driver_execute_immediate(dbString *)
```

$GISBASE/include/grass/dbstubs.h:17  def: ~/dev/db/stubs/execute.c:4

## db__driver_fetch

```c
extern int db__driver_fetch(dbCursor *, int, int *)
```

$GISBASE/include/grass/dbstubs.h:18  def: ~/dev/db/stubs/fetch.c:4

## db__driver_find_database

```c
extern int db__driver_find_database(dbHandle *, int *)
```

$GISBASE/include/grass/dbstubs.h:19  def: ~/dev/db/stubs/finddb.c:4

## db__driver_finish

```c
extern int db__driver_finish(void)
```

$GISBASE/include/grass/dbstubs.h:20  def: ~/dev/db/stubs/finish.c:4

## db__driver_get_num_rows

```c
extern int db__driver_get_num_rows(dbCursor *)
```

$GISBASE/include/grass/dbstubs.h:32  def: ~/dev/db/stubs/rows.c:4

## db__driver_grant_on_table

```c
extern int db__driver_grant_on_table(dbString *, int, int)
```

$GISBASE/include/grass/dbstubs.h:31  def: ~/dev/db/stubs/priv.c:4

## db__driver_init

```c
extern int db__driver_init(int, char **)
```

$GISBASE/include/grass/dbstubs.h:21  def: ~/dev/db/stubs/init.c:4

## db__driver_insert

```c
extern int db__driver_insert(dbCursor *)
```

$GISBASE/include/grass/dbstubs.h:22  def: ~/dev/db/stubs/insert.c:4

## db__driver_list_databases

```c
extern int db__driver_list_databases(dbString *, int, dbHandle **, int *)
```

$GISBASE/include/grass/dbstubs.h:25  def: ~/dev/db/stubs/listdb.c:4

## db__driver_list_indexes

```c
extern int db__driver_list_indexes(dbString *, dbIndex **, int *)
```

$GISBASE/include/grass/dbstubs.h:23  def: ~/dev/db/stubs/list_index.c:4

## db__driver_list_tables

```c
extern int db__driver_list_tables(dbString **, int *, int)
```

$GISBASE/include/grass/dbstubs.h:24  def: ~/dev/db/stubs/list_tables.c:4

## db__driver_open_database

```c
extern int db__driver_open_database(dbHandle *)
```

$GISBASE/include/grass/dbstubs.h:30  def: ~/dev/db/stubs/opendb.c:4

## db__driver_open_insert_cursor

```c
extern int db__driver_open_insert_cursor(dbCursor *)
```

$GISBASE/include/grass/dbstubs.h:26  def: ~/dev/db/stubs/open_insert.c:4

## db__driver_open_select_cursor

```c
extern int db__driver_open_select_cursor(dbString *, dbCursor *, int)
```

$GISBASE/include/grass/dbstubs.h:27  def: ~/dev/db/stubs/open_select.c:4

## db__driver_open_update_cursor

```c
extern int db__driver_open_update_cursor(dbString *, dbString *, dbCursor *, int)
```

$GISBASE/include/grass/dbstubs.h:28  def: ~/dev/db/stubs/open_update.c:4

## db__driver_update

```c
extern int db__driver_update(dbCursor *)
```

$GISBASE/include/grass/dbstubs.h:35  def: ~/dev/db/stubs/update.c:4

## int

```c
extern int (*db_driver_add_column)(dbString *, dbColumn *)
```

$GISBASE/include/grass/dbstubs.h:76

