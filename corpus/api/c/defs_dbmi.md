# lib/db - `defs/dbmi.h`

381 documented prototypes. Header: `$GISBASE/include/grass/defs/dbmi.h`.

## db_CatValArray_alloc

```c
int db_CatValArray_alloc(dbCatValArray *, int)
```

$GISBASE/include/grass/defs/dbmi.h:22  def: ~/dev/db/dbmi_base/value.c:399

## db_CatValArray_free

```c
void db_CatValArray_free(dbCatValArray *)
```

$GISBASE/include/grass/defs/dbmi.h:24  def: ~/dev/db/dbmi_base/value.c:371

## db_CatValArray_get_value

```c
int db_CatValArray_get_value(dbCatValArray *, int, dbCatVal **)
```

$GISBASE/include/grass/defs/dbmi.h:28  def: ~/dev/db/dbmi_client/select.c:466

## db_CatValArray_get_value_double

```c
int db_CatValArray_get_value_double(dbCatValArray *, int, double *)
```

$GISBASE/include/grass/defs/dbmi.h:30  def: ~/dev/db/dbmi_client/select.c:516

## db_CatValArray_get_value_int

```c
int db_CatValArray_get_value_int(dbCatValArray *, int, int *)
```

$GISBASE/include/grass/defs/dbmi.h:29  def: ~/dev/db/dbmi_client/select.c:491

## db_CatValArray_init

```c
void db_CatValArray_init(dbCatValArray *)
```

$GISBASE/include/grass/defs/dbmi.h:25  def: ~/dev/db/dbmi_base/value.c:359

## db_CatValArray_realloc

```c
int db_CatValArray_realloc(dbCatValArray *, int)
```

$GISBASE/include/grass/defs/dbmi.h:23  def: ~/dev/db/dbmi_base/value.c:418

## db_CatValArray_sort

```c
void db_CatValArray_sort(dbCatValArray *)
```

$GISBASE/include/grass/defs/dbmi.h:26  def: ~/dev/db/dbmi_client/select.c:418

## db_CatValArray_sort_by_value

```c
int db_CatValArray_sort_by_value(dbCatValArray *)
```

$GISBASE/include/grass/defs/dbmi.h:27  def: ~/dev/db/dbmi_client/select.c:431

## db_Cstring_to_lowercase

```c
void db_Cstring_to_lowercase(char *)
```

$GISBASE/include/grass/defs/dbmi.h:4  def: ~/dev/db/dbmi_base/case.c:42

## db_Cstring_to_uppercase

```c
void db_Cstring_to_uppercase(char *)
```

$GISBASE/include/grass/defs/dbmi.h:5  def: ~/dev/db/dbmi_base/case.c:53

## db__add_cursor_to_driver_state

```c
void db__add_cursor_to_driver_state(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:7  def: ~/dev/db/dbmi_driver/driver_state.c:75

## db__close_all_cursors

```c
void db__close_all_cursors(void)
```

$GISBASE/include/grass/defs/dbmi.h:35  def: ~/dev/db/dbmi_driver/driver_state.c:117

## db__drop_cursor_from_driver_state

```c
void db__drop_cursor_from_driver_state(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:112  def: ~/dev/db/dbmi_driver/driver_state.c:105

## db__get_driver_state

```c
dbDriverState *db__get_driver_state(void)
```

$GISBASE/include/grass/defs/dbmi.h:159  def: ~/dev/db/dbmi_driver/driver_state.c:31

## db__init_driver_state

```c
void db__init_driver_state(void)
```

$GISBASE/include/grass/defs/dbmi.h:195  def: ~/dev/db/dbmi_driver/driver_state.c:21

## db__mark_database_closed

```c
void db__mark_database_closed(void)
```

$GISBASE/include/grass/defs/dbmi.h:209  def: ~/dev/db/dbmi_driver/driver_state.c:63

## db__mark_database_open

```c
void db__mark_database_open(const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:210  def: ~/dev/db/dbmi_driver/driver_state.c:53

## db__recv_char

```c
int db__recv_char(char *)
```

$GISBASE/include/grass/defs/dbmi.h:228  def: ~/dev/db/dbmi_base/xdrchar.c:43

## db__recv_column_default_value

```c
int db__recv_column_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:229  def: ~/dev/db/dbmi_base/xdrcolumn.c:118

## db__recv_column_definition

```c
int db__recv_column_definition(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:230  def: ~/dev/db/dbmi_base/xdrcolumn.c:51

## db__recv_column_value

```c
int db__recv_column_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:231  def: ~/dev/db/dbmi_base/xdrcolumn.c:92

## db__recv_datetime

```c
int db__recv_datetime(dbDateTime *)
```

$GISBASE/include/grass/defs/dbmi.h:232  def: ~/dev/db/dbmi_base/xdrdatetime.c:45

## db__recv_double

```c
int db__recv_double(double *)
```

$GISBASE/include/grass/defs/dbmi.h:233  def: ~/dev/db/dbmi_base/xdrdouble.c:40

## db__recv_double_array

```c
int db__recv_double_array(double **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:234  def: ~/dev/db/dbmi_base/xdrdouble.c:88

## db__recv_float

```c
int db__recv_float(float *)
```

$GISBASE/include/grass/defs/dbmi.h:235  def: ~/dev/db/dbmi_base/xdrfloat.c:42

## db__recv_float_array

```c
int db__recv_float_array(float **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:236  def: ~/dev/db/dbmi_base/xdrfloat.c:90

## db__recv_handle

```c
int db__recv_handle(dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:237  def: ~/dev/db/dbmi_base/xdrhandle.c:38

## db__recv_index

```c
int db__recv_index(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:238  def: ~/dev/db/dbmi_base/xdrindex.c:66

## db__recv_index_array

```c
int db__recv_index_array(dbIndex **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:239  def: ~/dev/db/dbmi_base/xdrindex.c:93

## db__recv_int

```c
int db__recv_int(int *)
```

$GISBASE/include/grass/defs/dbmi.h:240  def: ~/dev/db/dbmi_base/xdrint.c:42

## db__recv_int_array

```c
int db__recv_int_array(int **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:241  def: ~/dev/db/dbmi_base/xdrint.c:90

## db__recv_procnum

```c
int db__recv_procnum(int *)
```

$GISBASE/include/grass/defs/dbmi.h:242  def: ~/dev/db/dbmi_base/xdrprocedure.c:50

## db__recv_return_code

```c
int db__recv_return_code(int *)
```

$GISBASE/include/grass/defs/dbmi.h:243  def: ~/dev/db/dbmi_base/ret_codes.c:49

## db__recv_short

```c
int db__recv_short(short *)
```

$GISBASE/include/grass/defs/dbmi.h:244  def: ~/dev/db/dbmi_base/xdrshort.c:44

## db__recv_short_array

```c
int db__recv_short_array(short **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:245  def: ~/dev/db/dbmi_base/xdrshort.c:92

## db__recv_string

```c
int db__recv_string(dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:246  def: ~/dev/db/dbmi_base/xdrstring.c:115

## db__recv_string_array

```c
int db__recv_string_array(dbString **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:247  def: ~/dev/db/dbmi_base/xdrstring.c:44

## db__recv_table_data

```c
int db__recv_table_data(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:248  def: ~/dev/db/dbmi_base/xdrtable.c:99

## db__recv_table_definition

```c
int db__recv_table_definition(dbTable **)
```

$GISBASE/include/grass/defs/dbmi.h:249  def: ~/dev/db/dbmi_base/xdrtable.c:49

## db__recv_token

```c
int db__recv_token(dbToken *)
```

$GISBASE/include/grass/defs/dbmi.h:250  def: ~/dev/db/dbmi_base/xdrtoken.c:34

## db__recv_value

```c
int db__recv_value(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:251  def: ~/dev/db/dbmi_base/xdrvalue.c:60

## db__send_Cstring

```c
int db__send_Cstring(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:252  def: ~/dev/db/dbmi_base/xdrstring.c:148

## db__send_char

```c
int db__send_char(int)
```

$GISBASE/include/grass/defs/dbmi.h:253  def: ~/dev/db/dbmi_base/xdrchar.c:22

## db__send_column_default_value

```c
int db__send_column_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:254  def: ~/dev/db/dbmi_base/xdrcolumn.c:105

## db__send_column_definition

```c
int db__send_column_definition(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:255  def: ~/dev/db/dbmi_base/xdrcolumn.c:23

## db__send_column_value

```c
int db__send_column_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:256  def: ~/dev/db/dbmi_base/xdrcolumn.c:79

## db__send_datetime

```c
int db__send_datetime(dbDateTime *)
```

$GISBASE/include/grass/defs/dbmi.h:257  def: ~/dev/db/dbmi_base/xdrdatetime.c:23

## db__send_double

```c
int db__send_double(double)
```

$GISBASE/include/grass/defs/dbmi.h:258  def: ~/dev/db/dbmi_base/xdrdouble.c:22

## db__send_double_array

```c
int db__send_double_array(const double *, int)
```

$GISBASE/include/grass/defs/dbmi.h:259  def: ~/dev/db/dbmi_base/xdrdouble.c:61

## db__send_failure

```c
int db__send_failure(void)
```

$GISBASE/include/grass/defs/dbmi.h:260  def: ~/dev/db/dbmi_base/ret_codes.c:35

## db__send_float

```c
int db__send_float(float)
```

$GISBASE/include/grass/defs/dbmi.h:261  def: ~/dev/db/dbmi_base/xdrfloat.c:22

## db__send_float_array

```c
int db__send_float_array(const float *, int)
```

$GISBASE/include/grass/defs/dbmi.h:262  def: ~/dev/db/dbmi_base/xdrfloat.c:63

## db__send_handle

```c
int db__send_handle(dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:263  def: ~/dev/db/dbmi_base/xdrhandle.c:23

## db__send_index

```c
int db__send_index(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:264  def: ~/dev/db/dbmi_base/xdrindex.c:23

## db__send_index_array

```c
int db__send_index_array(dbIndex *, int)
```

$GISBASE/include/grass/defs/dbmi.h:265  def: ~/dev/db/dbmi_base/xdrindex.c:48

## db__send_int

```c
int db__send_int(int)
```

$GISBASE/include/grass/defs/dbmi.h:266  def: ~/dev/db/dbmi_base/xdrint.c:22

## db__send_int_array

```c
int db__send_int_array(const int *, int)
```

$GISBASE/include/grass/defs/dbmi.h:267  def: ~/dev/db/dbmi_base/xdrint.c:63

## db__send_procedure_not_implemented

```c
int db__send_procedure_not_implemented(int)
```

$GISBASE/include/grass/defs/dbmi.h:268  def: ~/dev/db/dbmi_base/xdrprocedure.c:79

## db__send_procedure_ok

```c
int db__send_procedure_ok(int)
```

$GISBASE/include/grass/defs/dbmi.h:269  def: ~/dev/db/dbmi_base/xdrprocedure.c:67

## db__send_short

```c
int db__send_short(int)
```

$GISBASE/include/grass/defs/dbmi.h:270  def: ~/dev/db/dbmi_base/xdrshort.c:23

## db__send_short_array

```c
int db__send_short_array(const short *, int)
```

$GISBASE/include/grass/defs/dbmi.h:271  def: ~/dev/db/dbmi_base/xdrshort.c:65

## db__send_string

```c
int db__send_string(dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:272  def: ~/dev/db/dbmi_base/xdrstring.c:84

## db__send_string_array

```c
int db__send_string_array(dbString *, int)
```

$GISBASE/include/grass/defs/dbmi.h:273  def: ~/dev/db/dbmi_base/xdrstring.c:24

## db__send_success

```c
int db__send_success(void)
```

$GISBASE/include/grass/defs/dbmi.h:274  def: ~/dev/db/dbmi_base/ret_codes.c:24

## db__send_table_data

```c
int db__send_table_data(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:275  def: ~/dev/db/dbmi_base/xdrtable.c:79

## db__send_table_definition

```c
int db__send_table_definition(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:276  def: ~/dev/db/dbmi_base/xdrtable.c:24

## db__send_token

```c
int db__send_token(dbToken *)
```

$GISBASE/include/grass/defs/dbmi.h:277  def: ~/dev/db/dbmi_base/xdrtoken.c:22

## db__send_value

```c
int db__send_value(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:278  def: ~/dev/db/dbmi_base/xdrvalue.c:26

## db__set_protocol_fds

```c
void db__set_protocol_fds(FILE *, FILE *)
```

$GISBASE/include/grass/defs/dbmi.h:320  def: ~/dev/db/dbmi_base/xdr.c:73

## db__start_procedure_call

```c
int db__start_procedure_call(int)
```

$GISBASE/include/grass/defs/dbmi.h:352  def: ~/dev/db/dbmi_base/xdrprocedure.c:23

## db__test_database_open

```c
int db__test_database_open(void)
```

$GISBASE/include/grass/defs/dbmi.h:371  def: ~/dev/db/dbmi_driver/driver_state.c:42

## db_add_column

```c
int db_add_column(dbDriver *, dbString *, dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:6  def: ~/dev/db/dbmi_client/c_add_col.c:25

## db_alloc_cursor_column_flags

```c
int db_alloc_cursor_column_flags(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:8  def: ~/dev/db/dbmi_base/cursor.c:272

## db_alloc_cursor_table

```c
int db_alloc_cursor_table(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:9  def: ~/dev/db/dbmi_base/cursor.c:35

## db_alloc_dirent_array

```c
dbDirent *db_alloc_dirent_array(int)
```

$GISBASE/include/grass/defs/dbmi.h:11  def: ~/dev/db/dbmi_base/dirent.c:164

## db_alloc_handle_array

```c
dbHandle *db_alloc_handle_array(int)
```

$GISBASE/include/grass/defs/dbmi.h:12  def: ~/dev/db/dbmi_base/handle.c:106

## db_alloc_index_array

```c
dbIndex *db_alloc_index_array(int)
```

$GISBASE/include/grass/defs/dbmi.h:13  def: ~/dev/db/dbmi_base/index.c:71

## db_alloc_index_columns

```c
int db_alloc_index_columns(dbIndex *, int)
```

$GISBASE/include/grass/defs/dbmi.h:14  def: ~/dev/db/dbmi_base/index.c:54

## db_alloc_string_array

```c
dbString *db_alloc_string_array(int)
```

$GISBASE/include/grass/defs/dbmi.h:15  def: ~/dev/db/dbmi_base/string.c:179

## db_alloc_table

```c
dbTable *db_alloc_table(int)
```

$GISBASE/include/grass/defs/dbmi.h:16  def: ~/dev/db/dbmi_base/table.c:26

## db_append_string

```c
int db_append_string(dbString *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:17  def: ~/dev/db/dbmi_base/string.c:203

## db_append_table_column

```c
int db_append_table_column(dbTable *, dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:10  def: ~/dev/db/dbmi_base/table.c:372

## db_auto_print_errors

```c
void db_auto_print_errors(int)
```

$GISBASE/include/grass/defs/dbmi.h:18  def: ~/dev/db/dbmi_base/error.c:245

## db_auto_print_protocol_errors

```c
void db_auto_print_protocol_errors(int)
```

$GISBASE/include/grass/defs/dbmi.h:19  def: ~/dev/db/dbmi_base/error.c:256

## db_begin_transaction

```c
int db_begin_transaction(dbDriver *)
```

$GISBASE/include/grass/defs/dbmi.h:121  def: ~/dev/db/dbmi_client/c_execute.c:53

## db_bind_update

```c
int db_bind_update(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:20  def: ~/dev/db/dbmi_client/c_bindupdate.c:23

## db_calloc

```c
void *db_calloc(int, int)
```

$GISBASE/include/grass/defs/dbmi.h:21  def: ~/dev/db/dbmi_base/alloc.c:67

## db_char_to_lowercase

```c
void db_char_to_lowercase(char *)
```

$GISBASE/include/grass/defs/dbmi.h:31  def: ~/dev/db/dbmi_base/case.c:20

## db_char_to_uppercase

```c
void db_char_to_uppercase(char *)
```

$GISBASE/include/grass/defs/dbmi.h:32  def: ~/dev/db/dbmi_base/case.c:31

## db_clear_error

```c
void db_clear_error(void)
```

$GISBASE/include/grass/defs/dbmi.h:33  def: ~/dev/db/dbmi_base/error.c:168

## db_clone_table

```c
dbTable *db_clone_table(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:34  def: ~/dev/db/dbmi_base/table.c:394

## db_close_cursor

```c
int db_close_cursor(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:36  def: ~/dev/db/dbmi_client/c_close_cur.c:24

## db_close_database

```c
int db_close_database(dbDriver *)
```

$GISBASE/include/grass/defs/dbmi.h:37  def: ~/dev/db/dbmi_client/c_closedb.c:23

## db_close_database_shutdown_driver

```c
int db_close_database_shutdown_driver(dbDriver *)
```

$GISBASE/include/grass/defs/dbmi.h:38  def: ~/dev/db/dbmi_client/db.c:58

## db_column_Ctype

```c
int db_column_Ctype(dbDriver *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:40  def: ~/dev/db/dbmi_client/column.c:96

## db_column_sqltype

```c
int db_column_sqltype(dbDriver *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:39  def: ~/dev/db/dbmi_client/column.c:48

## db_commit_transaction

```c
int db_commit_transaction(dbDriver *)
```

$GISBASE/include/grass/defs/dbmi.h:122  def: ~/dev/db/dbmi_client/c_execute.c:79

## db_convert_Cstring_to_column_default_value

```c
int db_convert_Cstring_to_column_default_value(const char *, dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:41  def: ~/dev/db/dbmi_base/columnfmt.c:41

## db_convert_Cstring_to_column_value

```c
int db_convert_Cstring_to_column_value(const char *, dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:42  def: ~/dev/db/dbmi_base/columnfmt.c:23

## db_convert_Cstring_to_value

```c
int db_convert_Cstring_to_value(const char *, int, dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:43  def: ~/dev/db/dbmi_base/valuefmt.c:29

## db_convert_Cstring_to_value_datetime

```c
int db_convert_Cstring_to_value_datetime(const char *, int, dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:44  def: ~/dev/db/dbmi_base/datetime.c:201

## db_convert_column_default_value_to_string

```c
int db_convert_column_default_value_to_string(dbColumn *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:45  def: ~/dev/db/dbmi_base/columnfmt.c:78

## db_convert_column_value_to_string

```c
int db_convert_column_value_to_string(dbColumn *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:46  def: ~/dev/db/dbmi_base/columnfmt.c:60

## db_convert_value_datetime_into_string

```c
int db_convert_value_datetime_into_string(dbValue *, int, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:47  def: ~/dev/db/dbmi_base/datetime.c:29

## db_convert_value_to_string

```c
int db_convert_value_to_string(dbValue *, int, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:48  def: ~/dev/db/dbmi_base/valuefmt.c:66

## db_copy_column

```c
dbColumn *db_copy_column(dbColumn *, dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:49  def: ~/dev/db/dbmi_base/column.c:470

## db_copy_dbmscap_entry

```c
void db_copy_dbmscap_entry(dbDbmscap *, dbDbmscap *)
```

$GISBASE/include/grass/defs/dbmi.h:50  def: ~/dev/db/dbmi_base/dbmscap.c:76

## db_copy_string

```c
int db_copy_string(dbString *, const dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:51  def: ~/dev/db/dbmi_base/string.c:228

## db_copy_table

```c
int db_copy_table(const char *, const char *, const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:53  def: ~/dev/db/dbmi_client/copy_tab.c:440

## db_copy_table_by_ints

```c
int db_copy_table_by_ints(const char *, const char *, const char *, const char *, const char *, const char *, const char *, int *, int)
```

$GISBASE/include/grass/defs/dbmi.h:59  def: ~/dev/db/dbmi_client/copy_tab.c:511

## db_copy_table_select

```c
int db_copy_table_select(const char *, const char *, const char *, const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:57  def: ~/dev/db/dbmi_client/copy_tab.c:485

## db_copy_table_where

```c
int db_copy_table_where(const char *, const char *, const char *, const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:55  def: ~/dev/db/dbmi_client/copy_tab.c:462

## db_copy_value

```c
void db_copy_value(dbValue *, dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:62  def: ~/dev/db/dbmi_base/value.c:338

## db_create_database

```c
int db_create_database(dbDriver *, dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:63  def: ~/dev/db/dbmi_client/c_createdb.c:24

## db_create_index

```c
int db_create_index(dbDriver *, dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:64  def: ~/dev/db/dbmi_client/c_create_idx.c:25

## db_create_index2

```c
int db_create_index2(dbDriver *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:65  def: ~/dev/db/dbmi_client/c_create_idx.c:58

## db_create_table

```c
int db_create_table(dbDriver *, dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:66  def: ~/dev/db/dbmi_client/c_create_tab.c:24

## db_d_add_column

```c
int db_d_add_column(void)
```

$GISBASE/include/grass/defs/dbmi.h:67  def: ~/dev/db/dbmi_driver/d_add_col.c:23

## db_d_append_error

```c
void db_d_append_error(const char *, ...) __attribute__((format(printf, 1, 2)))
```

$GISBASE/include/grass/defs/dbmi.h:97  def: ~/dev/db/dbmi_driver/d_error.c:63

## db_d_begin_transaction

```c
int db_d_begin_transaction(void)
```

$GISBASE/include/grass/defs/dbmi.h:89  def: ~/dev/db/dbmi_driver/d_execute.c:53

## db_d_bind_update

```c
int db_d_bind_update(void)
```

$GISBASE/include/grass/defs/dbmi.h:68  def: ~/dev/db/dbmi_driver/d_bindupdate.c:22

## db_d_close_cursor

```c
int db_d_close_cursor(void)
```

$GISBASE/include/grass/defs/dbmi.h:70  def: ~/dev/db/dbmi_driver/d_close_cur.c:23

## db_d_close_database

```c
int db_d_close_database(void)
```

$GISBASE/include/grass/defs/dbmi.h:71  def: ~/dev/db/dbmi_driver/d_closedb.c:22

## db_d_commit_transaction

```c
int db_d_commit_transaction(void)
```

$GISBASE/include/grass/defs/dbmi.h:90  def: ~/dev/db/dbmi_driver/d_execute.c:77

## db_d_create_database

```c
int db_d_create_database(void)
```

$GISBASE/include/grass/defs/dbmi.h:72  def: ~/dev/db/dbmi_driver/d_createdb.c:23

## db_d_create_index

```c
int db_d_create_index(void)
```

$GISBASE/include/grass/defs/dbmi.h:73  def: ~/dev/db/dbmi_driver/d_create_idx.c:23

## db_d_create_table

```c
int db_d_create_table(void)
```

$GISBASE/include/grass/defs/dbmi.h:74  def: ~/dev/db/dbmi_driver/d_create_tab.c:23

## db_d_delete

```c
int db_d_delete(void)
```

$GISBASE/include/grass/defs/dbmi.h:75  def: ~/dev/db/dbmi_driver/d_delete.c:22

## db_d_delete_database

```c
int db_d_delete_database(void)
```

$GISBASE/include/grass/defs/dbmi.h:76  def: ~/dev/db/dbmi_driver/d_deletedb.c:23

## db_d_describe_table

```c
int db_d_describe_table(void)
```

$GISBASE/include/grass/defs/dbmi.h:77  def: ~/dev/db/dbmi_driver/d_desc_table.c:23

## db_d_drop_column

```c
int db_d_drop_column(void)
```

$GISBASE/include/grass/defs/dbmi.h:78  def: ~/dev/db/dbmi_driver/d_drop_col.c:23

## db_d_drop_index

```c
int db_d_drop_index(void)
```

$GISBASE/include/grass/defs/dbmi.h:79  def: ~/dev/db/dbmi_driver/d_drop_index.c:23

## db_d_drop_table

```c
int db_d_drop_table(void)
```

$GISBASE/include/grass/defs/dbmi.h:80  def: ~/dev/db/dbmi_driver/d_drop_tab.c:23

## db_d_execute_immediate

```c
int db_d_execute_immediate(void)
```

$GISBASE/include/grass/defs/dbmi.h:88  def: ~/dev/db/dbmi_driver/d_execute.c:23

## db_d_fetch

```c
int db_d_fetch(void)
```

$GISBASE/include/grass/defs/dbmi.h:91  def: ~/dev/db/dbmi_driver/d_fetch.c:24

## db_d_find_database

```c
int db_d_find_database(void)
```

$GISBASE/include/grass/defs/dbmi.h:92  def: ~/dev/db/dbmi_driver/d_finddb.c:23

## db_d_get_num_rows

```c
int db_d_get_num_rows(void)
```

$GISBASE/include/grass/defs/dbmi.h:93  def: ~/dev/db/dbmi_driver/d_rows.c:22

## db_d_grant_on_table

```c
int db_d_grant_on_table(void)
```

$GISBASE/include/grass/defs/dbmi.h:94  def: ~/dev/db/dbmi_driver/d_priv.c:23

## db_d_init_error

```c
void db_d_init_error(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:96  def: ~/dev/db/dbmi_driver/d_error.c:44

## db_d_insert

```c
int db_d_insert(void)
```

$GISBASE/include/grass/defs/dbmi.h:95  def: ~/dev/db/dbmi_driver/d_insert.c:22

## db_d_list_databases

```c
int db_d_list_databases(void)
```

$GISBASE/include/grass/defs/dbmi.h:100  def: ~/dev/db/dbmi_driver/d_listdb.c:23

## db_d_list_indexes

```c
int db_d_list_indexes(void)
```

$GISBASE/include/grass/defs/dbmi.h:101  def: ~/dev/db/dbmi_driver/d_list_idx.c:23

## db_d_list_tables

```c
int db_d_list_tables(void)
```

$GISBASE/include/grass/defs/dbmi.h:102  def: ~/dev/db/dbmi_driver/d_list_tabs.c:22

## db_d_open_database

```c
int db_d_open_database(void)
```

$GISBASE/include/grass/defs/dbmi.h:103  def: ~/dev/db/dbmi_driver/d_opendb.c:23

## db_d_open_insert_cursor

```c
int db_d_open_insert_cursor(void)
```

$GISBASE/include/grass/defs/dbmi.h:104  def: ~/dev/db/dbmi_driver/d_openinsert.c:22

## db_d_open_select_cursor

```c
int db_d_open_select_cursor(void)
```

$GISBASE/include/grass/defs/dbmi.h:105  def: ~/dev/db/dbmi_driver/d_openselect.c:23

## db_d_open_update_cursor

```c
int db_d_open_update_cursor(void)
```

$GISBASE/include/grass/defs/dbmi.h:106  def: ~/dev/db/dbmi_driver/d_openupdate.c:23

## db_d_report_error

```c
void db_d_report_error(void)
```

$GISBASE/include/grass/defs/dbmi.h:98  def: ~/dev/db/dbmi_driver/d_error.c:91

## db_d_update

```c
int db_d_update(void)
```

$GISBASE/include/grass/defs/dbmi.h:116  def: ~/dev/db/dbmi_driver/d_update.c:22

## db_d_version

```c
int db_d_version(void)
```

$GISBASE/include/grass/defs/dbmi.h:117  def: ~/dev/db/dbmi_driver/d_version.c:21

## db_dbmscap_filename

```c
const char *db_dbmscap_filename(void)
```

$GISBASE/include/grass/defs/dbmi.h:69  def: ~/dev/db/dbmi_base/dbmscap.c:54

## db_debug

```c
void db_debug(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:81  def: ~/dev/db/dbmi_base/error.c:224

## db_debug_off

```c
void db_debug_off(void)
```

$GISBASE/include/grass/defs/dbmi.h:82  def: ~/dev/db/dbmi_base/error.c:214

## db_debug_on

```c
void db_debug_on(void)
```

$GISBASE/include/grass/defs/dbmi.h:83  def: ~/dev/db/dbmi_base/error.c:206

## db_delete

```c
int db_delete(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:84  def: ~/dev/db/dbmi_client/c_delete.c:23

## db_delete_database

```c
int db_delete_database(dbDriver *, dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:85  def: ~/dev/db/dbmi_client/c_deletedb.c:24

## db_delete_table

```c
int db_delete_table(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:86  def: ~/dev/db/dbmi_client/delete_tab.c:26

## db_describe_table

```c
int db_describe_table(dbDriver *, dbString *, dbTable **)
```

$GISBASE/include/grass/defs/dbmi.h:87  def: ~/dev/db/dbmi_client/c_desc_table.c:25

## db_dirent

```c
dbDirent *db_dirent(const char *, int *)
```

$GISBASE/include/grass/defs/dbmi.h:99  def: ~/dev/db/dbmi_base/dirent.c:49

## db_double_quote_string

```c
void db_double_quote_string(dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:107  def: ~/dev/db/dbmi_base/string.c:238

## db_driver

```c
int db_driver(int, char **)
```

$GISBASE/include/grass/defs/dbmi.h:108  def: ~/dev/db/dbmi_driver/driver.c:34

## db_driver_mkdir

```c
int db_driver_mkdir(const char *, int, int)
```

$GISBASE/include/grass/defs/dbmi.h:110  def: ~/dev/db/dbmi_driver/d_mkdir.c:33

## db_drop_column

```c
int db_drop_column(dbDriver *, dbString *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:111  def: ~/dev/db/dbmi_client/c_drop_col.c:25

## db_drop_index

```c
int db_drop_index(dbDriver *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:113  def: ~/dev/db/dbmi_client/c_drop_index.c:24

## db_drop_table

```c
int db_drop_table(dbDriver *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:114  def: ~/dev/db/dbmi_client/c_drop_tab.c:25

## db_drop_token

```c
void db_drop_token(dbToken)
```

$GISBASE/include/grass/defs/dbmi.h:115  def: ~/dev/db/dbmi_base/token.c:39

## db_enlarge_string

```c
int db_enlarge_string(dbString *, int)
```

$GISBASE/include/grass/defs/dbmi.h:118  def: ~/dev/db/dbmi_base/string.c:118

## db_error

```c
void db_error(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:119  def: ~/dev/db/dbmi_base/error.c:67

## db_execute_immediate

```c
int db_execute_immediate(dbDriver *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:120  def: ~/dev/db/dbmi_client/c_execute.c:24

## db_fetch

```c
int db_fetch(dbCursor *, int, int *)
```

$GISBASE/include/grass/defs/dbmi.h:123  def: ~/dev/db/dbmi_client/c_fetch.c:25

## db_find_database

```c
int db_find_database(dbDriver *, dbHandle *, int *)
```

$GISBASE/include/grass/defs/dbmi.h:124  def: ~/dev/db/dbmi_client/c_finddb.c:26

## db_find_token

```c
dbAddress db_find_token(dbToken)
```

$GISBASE/include/grass/defs/dbmi.h:125  def: ~/dev/db/dbmi_base/token.c:27

## db_free

```c
void db_free(void *)
```

$GISBASE/include/grass/defs/dbmi.h:126  def: ~/dev/db/dbmi_base/alloc.c:109

## db_free_column

```c
void db_free_column(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:127  def: ~/dev/db/dbmi_base/column.c:452

## db_free_cursor

```c
void db_free_cursor(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:128  def: ~/dev/db/dbmi_base/cursor.c:48

## db_free_cursor_column_flags

```c
void db_free_cursor_column_flags(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:129  def: ~/dev/db/dbmi_base/cursor.c:291

## db_free_dbmscap

```c
void db_free_dbmscap(dbDbmscap *)
```

$GISBASE/include/grass/defs/dbmi.h:130  def: ~/dev/db/dbmi_base/dbmscap.c:261

## db_free_dirent_array

```c
void db_free_dirent_array(dbDirent *, int)
```

$GISBASE/include/grass/defs/dbmi.h:131  def: ~/dev/db/dbmi_base/dirent.c:115

## db_free_handle

```c
void db_free_handle(dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:132  def: ~/dev/db/dbmi_base/handle.c:76

## db_free_handle_array

```c
void db_free_handle_array(dbHandle *, int)
```

$GISBASE/include/grass/defs/dbmi.h:133  def: ~/dev/db/dbmi_base/handle.c:88

## db_free_index

```c
void db_free_index(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:134  def: ~/dev/db/dbmi_base/index.c:37

## db_free_index_array

```c
void db_free_index_array(dbIndex *, int)
```

$GISBASE/include/grass/defs/dbmi.h:135  def: ~/dev/db/dbmi_base/index.c:90

## db_free_string

```c
void db_free_string(dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:136  def: ~/dev/db/dbmi_base/string.c:148

## db_free_string_array

```c
void db_free_string_array(dbString *, int)
```

$GISBASE/include/grass/defs/dbmi.h:137  def: ~/dev/db/dbmi_base/string.c:161

## db_free_table

```c
void db_free_table(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:138  def: ~/dev/db/dbmi_base/table.c:66

## db_get_column

```c
int db_get_column(dbDriver *, const char *, const char *, dbColumn **)
```

$GISBASE/include/grass/defs/dbmi.h:139  def: ~/dev/db/dbmi_client/column.c:121

## db_get_column_default_value

```c
dbValue *db_get_column_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:140  def: ~/dev/db/dbmi_base/column.c:37

## db_get_column_description

```c
const char *db_get_column_description(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:141  def: ~/dev/db/dbmi_base/column.c:442

## db_get_column_host_type

```c
int db_get_column_host_type(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:142  def: ~/dev/db/dbmi_base/column.c:152

## db_get_column_length

```c
int db_get_column_length(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:143  def: ~/dev/db/dbmi_base/column.c:301

## db_get_column_name

```c
const char *db_get_column_name(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:144  def: ~/dev/db/dbmi_base/column.c:416

## db_get_column_precision

```c
int db_get_column_precision(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:145  def: ~/dev/db/dbmi_base/column.c:115

## db_get_column_scale

```c
int db_get_column_scale(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:146  def: ~/dev/db/dbmi_base/column.c:92

## db_get_column_select_priv

```c
int db_get_column_select_priv(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:147  def: ~/dev/db/dbmi_base/column.c:344

## db_get_column_sqltype

```c
int db_get_column_sqltype(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:148  def: ~/dev/db/dbmi_base/column.c:140

## db_get_column_update_priv

```c
int db_get_column_update_priv(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:149  def: ~/dev/db/dbmi_base/column.c:376

## db_get_column_value

```c
dbValue *db_get_column_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:150  def: ~/dev/db/dbmi_base/column.c:25

## db_get_connection

```c
int db_get_connection(dbConnection *)
```

$GISBASE/include/grass/defs/dbmi.h:151  def: ~/dev/db/dbmi_base/connect.c:71

## db_get_cursor_number_of_columns

```c
int db_get_cursor_number_of_columns(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:152  def: ~/dev/db/dbmi_base/cursor.c:390

## db_get_cursor_table

```c
dbTable *db_get_cursor_table(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:153  def: ~/dev/db/dbmi_base/cursor.c:64

## db_get_cursor_token

```c
dbToken db_get_cursor_token(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:154  def: ~/dev/db/dbmi_base/cursor.c:87

## db_get_default_database_name

```c
const char *db_get_default_database_name(void)
```

$GISBASE/include/grass/defs/dbmi.h:156  def: ~/dev/db/dbmi_base/default_name.c:41

## db_get_default_driver_name

```c
const char *db_get_default_driver_name(void)
```

$GISBASE/include/grass/defs/dbmi.h:155  def: ~/dev/db/dbmi_base/default_name.c:25

## db_get_default_group_name

```c
const char *db_get_default_group_name(void)
```

$GISBASE/include/grass/defs/dbmi.h:158  def: ~/dev/db/dbmi_base/default_name.c:73

## db_get_default_schema_name

```c
const char *db_get_default_schema_name(void)
```

$GISBASE/include/grass/defs/dbmi.h:157  def: ~/dev/db/dbmi_base/default_name.c:57

## db_get_error_code

```c
int db_get_error_code(void)
```

$GISBASE/include/grass/defs/dbmi.h:160  def: ~/dev/db/dbmi_base/error.c:123

## db_get_error_msg

```c
const char *db_get_error_msg(void)
```

$GISBASE/include/grass/defs/dbmi.h:161  def: ~/dev/db/dbmi_base/error.c:235

## db_get_error_who

```c
const char *db_get_error_who(void)
```

$GISBASE/include/grass/defs/dbmi.h:162  def: ~/dev/db/dbmi_base/error.c:57

## db_get_handle_dbname

```c
const char *db_get_handle_dbname(dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:163  def: ~/dev/db/dbmi_base/handle.c:54

## db_get_handle_dbschema

```c
const char *db_get_handle_dbschema(dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:164  def: ~/dev/db/dbmi_base/handle.c:66

## db_get_index_column_name

```c
const char *db_get_index_column_name(dbIndex *, int)
```

$GISBASE/include/grass/defs/dbmi.h:165  def: ~/dev/db/dbmi_base/index.c:192

## db_get_index_name

```c
const char *db_get_index_name(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:166  def: ~/dev/db/dbmi_base/index.c:122

## db_get_index_number_of_columns

```c
int db_get_index_number_of_columns(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:167  def: ~/dev/db/dbmi_base/index.c:160

## db_get_index_table_name

```c
const char *db_get_index_table_name(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:168  def: ~/dev/db/dbmi_base/index.c:148

## db_get_login

```c
int db_get_login(const char *, const char *, const char **, const char **, const char **, const char **)
```

$GISBASE/include/grass/defs/dbmi.h:393  def: ~/dev/db/dbmi_base/login.c:379

## db_get_login2

```c
int db_get_login2(const char *, const char *, const char **, const char **, const char **, const char **)
```

$GISBASE/include/grass/defs/dbmi.h:395  def: ~/dev/db/dbmi_base/login.c:358

## db_get_login_dump

```c
int db_get_login_dump(FILE *)
```

$GISBASE/include/grass/defs/dbmi.h:397  def: ~/dev/db/dbmi_base/login.c:393

## db_get_num_rows

```c
int db_get_num_rows(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:169  def: ~/dev/db/dbmi_client/c_rows.c:23

## db_get_string

```c
char *db_get_string(const dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:170  def: ~/dev/db/dbmi_base/string.c:138

## db_get_table_column

```c
dbColumn *db_get_table_column(dbTable *, int)
```

$GISBASE/include/grass/defs/dbmi.h:171  def: ~/dev/db/dbmi_base/table.c:307

## db_get_table_column_by_name

```c
dbColumn *db_get_table_column_by_name(dbTable *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:172  def: ~/dev/db/dbmi_base/table.c:323

## db_get_table_delete_priv

```c
int db_get_table_delete_priv(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:173  def: ~/dev/db/dbmi_base/table.c:293

## db_get_table_description

```c
const char *db_get_table_description(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:174  def: ~/dev/db/dbmi_base/table.c:124

## db_get_table_insert_priv

```c
int db_get_table_insert_priv(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:175  def: ~/dev/db/dbmi_base/table.c:261

## db_get_table_name

```c
const char *db_get_table_name(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:176  def: ~/dev/db/dbmi_base/table.c:99

## db_get_table_number_of_columns

```c
int db_get_table_number_of_columns(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:177  def: ~/dev/db/dbmi_base/table.c:136

## db_get_table_number_of_rows

```c
int db_get_table_number_of_rows(dbDriver *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:178  def: ~/dev/db/dbmi_client/table.c:108

## db_get_table_select_priv

```c
int db_get_table_select_priv(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:179  def: ~/dev/db/dbmi_base/table.c:197

## db_get_table_update_priv

```c
int db_get_table_update_priv(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:180  def: ~/dev/db/dbmi_base/table.c:229

## db_get_value_as_double

```c
double db_get_value_as_double(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:181  def: ~/dev/db/dbmi_base/value.c:63

## db_get_value_day

```c
int db_get_value_day(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:182  def: ~/dev/db/dbmi_base/value.c:126

## db_get_value_double

```c
double db_get_value_double(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:183  def: ~/dev/db/dbmi_base/value.c:48

## db_get_value_hour

```c
int db_get_value_hour(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:184  def: ~/dev/db/dbmi_base/value.c:138

## db_get_value_int

```c
int db_get_value_int(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:185  def: ~/dev/db/dbmi_base/value.c:36

## db_get_value_minute

```c
int db_get_value_minute(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:186  def: ~/dev/db/dbmi_base/value.c:150

## db_get_value_month

```c
int db_get_value_month(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:187  def: ~/dev/db/dbmi_base/value.c:114

## db_get_value_seconds

```c
double db_get_value_seconds(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:188  def: ~/dev/db/dbmi_base/value.c:162

## db_get_value_string

```c
const char *db_get_value_string(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:189  def: ~/dev/db/dbmi_base/value.c:90

## db_get_value_year

```c
int db_get_value_year(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:190  def: ~/dev/db/dbmi_base/value.c:102

## db_grant_on_table

```c
int db_grant_on_table(dbDriver *, const char *, int, int)
```

$GISBASE/include/grass/defs/dbmi.h:191  def: ~/dev/db/dbmi_client/c_priv.c:26

## db_gversion

```c
int db_gversion(dbDriver *, dbString *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:384  def: ~/dev/db/dbmi_client/c_version.c:28

## db_has_dbms

```c
int db_has_dbms(void)
```

$GISBASE/include/grass/defs/dbmi.h:192  def: ~/dev/db/dbmi_base/dbmscap.c:65

## db_init_column

```c
void db_init_column(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:193  def: ~/dev/db/dbmi_base/column.c:386

## db_init_cursor

```c
void db_init_cursor(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:194  def: ~/dev/db/dbmi_base/cursor.c:20

## db_init_handle

```c
void db_init_handle(dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:196  def: ~/dev/db/dbmi_base/handle.c:20

## db_init_index

```c
void db_init_index(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:197  def: ~/dev/db/dbmi_base/index.c:23

## db_init_string

```c
void db_init_string(dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:198  def: ~/dev/db/dbmi_base/string.c:23

## db_init_table

```c
void db_init_table(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:199  def: ~/dev/db/dbmi_base/table.c:54

## db_insert

```c
int db_insert(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:200  def: ~/dev/db/dbmi_client/c_insert.c:23

## db_interval_range

```c
void db_interval_range(int, int *, int *)
```

$GISBASE/include/grass/defs/dbmi.h:201  def: ~/dev/db/dbmi_base/interval.c:22

## db_isdir

```c
int db_isdir(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:202  def: ~/dev/db/dbmi_base/isdir.c:27

## db_legal_tablename

```c
int db_legal_tablename(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:203  def: ~/dev/db/dbmi_base/legal_dbname.c:29

## db_list_databases

```c
int db_list_databases(dbDriver *, dbString *, int, dbHandle **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:204  def: ~/dev/db/dbmi_client/c_listdb.c:27

## db_list_drivers

```c
const char *db_list_drivers(void)
```

$GISBASE/include/grass/defs/dbmi.h:205  def: ~/dev/db/dbmi_client/c_list_drivers.c:20

## db_list_indexes

```c
int db_list_indexes(dbDriver *, dbString *, dbIndex **, int *)
```

$GISBASE/include/grass/defs/dbmi.h:206  def: ~/dev/db/dbmi_client/c_list_idx.c:26

## db_list_tables

```c
int db_list_tables(dbDriver *, dbString **, int *, int)
```

$GISBASE/include/grass/defs/dbmi.h:207  def: ~/dev/db/dbmi_client/c_list_tabs.c:36

## db_malloc

```c
void *db_malloc(int)
```

$GISBASE/include/grass/defs/dbmi.h:208  def: ~/dev/db/dbmi_base/alloc.c:45

## db_memory_error

```c
void db_memory_error(void)
```

$GISBASE/include/grass/defs/dbmi.h:211  def: ~/dev/db/dbmi_base/error.c:131

## db_new_token

```c
dbToken db_new_token(dbAddress)
```

$GISBASE/include/grass/defs/dbmi.h:212  def: ~/dev/db/dbmi_base/token.c:52

## db_nocase_compare

```c
int db_nocase_compare(const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:213  def: ~/dev/db/dbmi_base/case.c:67

## db_noproc_error

```c
void db_noproc_error(int)
```

$GISBASE/include/grass/defs/dbmi.h:214  def: ~/dev/db/dbmi_base/error.c:156

## db_open_database

```c
int db_open_database(dbDriver *, dbHandle *)
```

$GISBASE/include/grass/defs/dbmi.h:215  def: ~/dev/db/dbmi_client/c_opendb.c:24

## db_open_insert_cursor

```c
int db_open_insert_cursor(dbDriver *, dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:216  def: ~/dev/db/dbmi_client/c_openinsert.c:24

## db_open_select_cursor

```c
int db_open_select_cursor(dbDriver *, dbString *, dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:217  def: ~/dev/db/dbmi_client/c_openselect.c:34

## db_open_update_cursor

```c
int db_open_update_cursor(dbDriver *, dbString *_name, dbString *, dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:218  def: ~/dev/db/dbmi_client/c_openupdate.c:27

## db_print_column_definition

```c
void db_print_column_definition(FILE *, dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:220  def: ~/dev/db/dbmi_client/printtab.c:48

## db_print_error

```c
void db_print_error(void)
```

$GISBASE/include/grass/defs/dbmi.h:221  def: ~/dev/db/dbmi_base/error.c:180

## db_print_index

```c
void db_print_index(FILE *, dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:222  def: ~/dev/db/dbmi_base/index.c:252

## db_print_table_definition

```c
void db_print_table_definition(FILE *, dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:223  def: ~/dev/db/dbmi_client/printtab.c:23

## db_procedure_not_implemented

```c
void db_procedure_not_implemented(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:224  def: ~/dev/db/dbmi_base/error.c:142

## db_protocol_error

```c
void db_protocol_error(void)
```

$GISBASE/include/grass/defs/dbmi.h:225  def: ~/dev/db/dbmi_base/error.c:83

## db_read_dbmscap

```c
dbDbmscap *db_read_dbmscap(void)
```

$GISBASE/include/grass/defs/dbmi.h:226  def: ~/dev/db/dbmi_base/dbmscap.c:95

## db_realloc

```c
void *db_realloc(void *, int)
```

$GISBASE/include/grass/defs/dbmi.h:227  def: ~/dev/db/dbmi_base/alloc.c:91

## db_select_CatValArray

```c
int db_select_CatValArray(dbDriver *, const char *, const char *, const char *, const char *, dbCatValArray *)
```

$GISBASE/include/grass/defs/dbmi.h:279  def: ~/dev/db/dbmi_client/select.c:270

## db_select_int

```c
int db_select_int(dbDriver *, const char *, const char *, const char *, int **)
```

$GISBASE/include/grass/defs/dbmi.h:281  def: ~/dev/db/dbmi_client/select.c:100

## db_select_value

```c
int db_select_value(dbDriver *, const char *, const char *, int, const char *, dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:282  def: ~/dev/db/dbmi_client/select.c:204

## db_set_column_description

```c
int db_set_column_description(dbColumn *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:284  def: ~/dev/db/dbmi_base/column.c:430

## db_set_column_has_defined_default_value

```c
void db_set_column_has_defined_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:285  def: ~/dev/db/dbmi_base/column.c:162

## db_set_column_has_undefined_default_value

```c
void db_set_column_has_undefined_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:286  def: ~/dev/db/dbmi_base/column.c:174

## db_set_column_host_type

```c
void db_set_column_host_type(dbColumn *, int)
```

$GISBASE/include/grass/defs/dbmi.h:287  def: ~/dev/db/dbmi_base/column.c:80

## db_set_column_length

```c
void db_set_column_length(dbColumn *, int)
```

$GISBASE/include/grass/defs/dbmi.h:288  def: ~/dev/db/dbmi_base/column.c:312

## db_set_column_name

```c
int db_set_column_name(dbColumn *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:289  def: ~/dev/db/dbmi_base/column.c:404

## db_set_column_null_allowed

```c
void db_set_column_null_allowed(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:290  def: ~/dev/db/dbmi_base/column.c:266

## db_set_column_precision

```c
void db_set_column_precision(dbColumn *, int)
```

$GISBASE/include/grass/defs/dbmi.h:291  def: ~/dev/db/dbmi_base/column.c:126

## db_set_column_scale

```c
void db_set_column_scale(dbColumn *, int)
```

$GISBASE/include/grass/defs/dbmi.h:292  def: ~/dev/db/dbmi_base/column.c:103

## db_set_column_select_priv_granted

```c
void db_set_column_select_priv_granted(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:293  def: ~/dev/db/dbmi_base/column.c:322

## db_set_column_select_priv_not_granted

```c
void db_set_column_select_priv_not_granted(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:294  def: ~/dev/db/dbmi_base/column.c:332

## db_set_column_sqltype

```c
void db_set_column_sqltype(dbColumn *, int)
```

$GISBASE/include/grass/defs/dbmi.h:295  def: ~/dev/db/dbmi_base/column.c:69

## db_set_column_update_priv_granted

```c
void db_set_column_update_priv_granted(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:296  def: ~/dev/db/dbmi_base/column.c:354

## db_set_column_update_priv_not_granted

```c
void db_set_column_update_priv_not_granted(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:297  def: ~/dev/db/dbmi_base/column.c:364

## db_set_column_use_default_value

```c
void db_set_column_use_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:298  def: ~/dev/db/dbmi_base/column.c:233

## db_set_connection

```c
int db_set_connection(dbConnection *)
```

$GISBASE/include/grass/defs/dbmi.h:299  def: ~/dev/db/dbmi_base/connect.c:26

## db_set_cursor_column_flag

```c
void db_set_cursor_column_flag(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:300  def: ~/dev/db/dbmi_base/cursor.c:353

## db_set_cursor_column_for_update

```c
void db_set_cursor_column_for_update(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:301  def: ~/dev/db/dbmi_base/cursor.c:304

## db_set_cursor_mode

```c
void db_set_cursor_mode(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:302  def: ~/dev/db/dbmi_base/cursor.c:183

## db_set_cursor_mode_insensitive

```c
void db_set_cursor_mode_insensitive(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:303  def: ~/dev/db/dbmi_base/cursor.c:223

## db_set_cursor_mode_scroll

```c
void db_set_cursor_mode_scroll(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:304  def: ~/dev/db/dbmi_base/cursor.c:193

## db_set_cursor_table

```c
void db_set_cursor_table(dbCursor *, dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:305  def: ~/dev/db/dbmi_base/cursor.c:75

## db_set_cursor_token

```c
void db_set_cursor_token(dbCursor *, dbToken)
```

$GISBASE/include/grass/defs/dbmi.h:306  def: ~/dev/db/dbmi_base/cursor.c:98

## db_set_cursor_type_insert

```c
void db_set_cursor_type_insert(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:307  def: ~/dev/db/dbmi_base/cursor.c:128

## db_set_cursor_type_readonly

```c
void db_set_cursor_type_readonly(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:308  def: ~/dev/db/dbmi_base/cursor.c:108

## db_set_cursor_type_update

```c
void db_set_cursor_type_update(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:309  def: ~/dev/db/dbmi_base/cursor.c:118

## db_set_default_connection

```c
int db_set_default_connection(void)
```

$GISBASE/include/grass/defs/dbmi.h:310  def: ~/dev/db/dbmi_base/default_name.c:93

## db_set_error_handler_driver

```c
void db_set_error_handler_driver(dbDriver *)
```

$GISBASE/include/grass/defs/dbmi.h:313  def: ~/dev/db/dbmi_client/handler.c:36

## db_set_error_who

```c
void db_set_error_who(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:311  def: ~/dev/db/dbmi_base/error.c:44

## db_set_handle

```c
int db_set_handle(dbHandle *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:312  def: ~/dev/db/dbmi_base/handle.c:36

## db_set_index_column_name

```c
int db_set_index_column_name(dbIndex *, int, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:315  def: ~/dev/db/dbmi_base/index.c:175

## db_set_index_name

```c
int db_set_index_name(dbIndex *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:316  def: ~/dev/db/dbmi_base/index.c:110

## db_set_index_table_name

```c
int db_set_index_table_name(dbIndex *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:317  def: ~/dev/db/dbmi_base/index.c:136

## db_set_index_type_non_unique

```c
int db_set_index_type_non_unique(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:318  def: ~/dev/db/dbmi_base/index.c:226

## db_set_index_type_unique

```c
int db_set_index_type_unique(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:319  def: ~/dev/db/dbmi_base/index.c:210

## db_set_login

```c
int db_set_login(const char *, const char *, const char *, const char *, const char *, const char *, int)
```

$GISBASE/include/grass/defs/dbmi.h:389  def: ~/dev/db/dbmi_base/login.c:287

## db_set_login2

```c
int db_set_login2(const char *, const char *, const char *, const char *, const char *, const char *, int)
```

$GISBASE/include/grass/defs/dbmi.h:391  def: ~/dev/db/dbmi_base/login.c:265

## db_set_string

```c
int db_set_string(dbString *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:321  def: ~/dev/db/dbmi_base/string.c:39

## db_set_string_no_copy

```c
int db_set_string_no_copy(dbString *, char *)
```

$GISBASE/include/grass/defs/dbmi.h:322  def: ~/dev/db/dbmi_base/string.c:53

## db_set_table_column

```c
int db_set_table_column(dbTable *, int, dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:323  def: ~/dev/db/dbmi_base/table.c:354

## db_set_table_delete_priv_granted

```c
void db_set_table_delete_priv_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:324  def: ~/dev/db/dbmi_base/table.c:271

## db_set_table_delete_priv_not_granted

```c
void db_set_table_delete_priv_not_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:325  def: ~/dev/db/dbmi_base/table.c:281

## db_set_table_description

```c
int db_set_table_description(dbTable *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:326  def: ~/dev/db/dbmi_base/table.c:112

## db_set_table_insert_priv_granted

```c
void db_set_table_insert_priv_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:327  def: ~/dev/db/dbmi_base/table.c:239

## db_set_table_insert_priv_not_granted

```c
void db_set_table_insert_priv_not_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:328  def: ~/dev/db/dbmi_base/table.c:249

## db_set_table_name

```c
int db_set_table_name(dbTable *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:329  def: ~/dev/db/dbmi_base/table.c:87

## db_set_table_select_priv_granted

```c
void db_set_table_select_priv_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:330  def: ~/dev/db/dbmi_base/table.c:175

## db_set_table_select_priv_not_granted

```c
void db_set_table_select_priv_not_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:331  def: ~/dev/db/dbmi_base/table.c:185

## db_set_table_update_priv_granted

```c
void db_set_table_update_priv_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:332  def: ~/dev/db/dbmi_base/table.c:207

## db_set_table_update_priv_not_granted

```c
void db_set_table_update_priv_not_granted(dbTable *)
```

$GISBASE/include/grass/defs/dbmi.h:333  def: ~/dev/db/dbmi_base/table.c:217

## db_set_value_datetime_current

```c
void db_set_value_datetime_current(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:334  def: ~/dev/db/dbmi_base/value.c:313

## db_set_value_datetime_not_current

```c
void db_set_value_datetime_not_current(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:335  def: ~/dev/db/dbmi_base/value.c:324

## db_set_value_day

```c
void db_set_value_day(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:336  def: ~/dev/db/dbmi_base/value.c:253

## db_set_value_double

```c
void db_set_value_double(dbValue *, double)
```

$GISBASE/include/grass/defs/dbmi.h:337  def: ~/dev/db/dbmi_base/value.c:205

## db_set_value_hour

```c
void db_set_value_hour(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:338  def: ~/dev/db/dbmi_base/value.c:265

## db_set_value_int

```c
void db_set_value_int(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:339  def: ~/dev/db/dbmi_base/value.c:193

## db_set_value_minute

```c
void db_set_value_minute(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:340  def: ~/dev/db/dbmi_base/value.c:277

## db_set_value_month

```c
void db_set_value_month(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:341  def: ~/dev/db/dbmi_base/value.c:241

## db_set_value_not_null

```c
void db_set_value_not_null(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:342  def: ~/dev/db/dbmi_base/value.c:182

## db_set_value_null

```c
void db_set_value_null(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:343  def: ~/dev/db/dbmi_base/value.c:172

## db_set_value_seconds

```c
void db_set_value_seconds(dbValue *, double)
```

$GISBASE/include/grass/defs/dbmi.h:344  def: ~/dev/db/dbmi_base/value.c:289

## db_set_value_string

```c
int db_set_value_string(dbValue *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:345  def: ~/dev/db/dbmi_base/value.c:217

## db_set_value_year

```c
void db_set_value_year(dbValue *, int)
```

$GISBASE/include/grass/defs/dbmi.h:346  def: ~/dev/db/dbmi_base/value.c:229

## db_shutdown_driver

```c
int db_shutdown_driver(dbDriver *)
```

$GISBASE/include/grass/defs/dbmi.h:347  def: ~/dev/db/dbmi_client/shutdown.c:33

## db_sizeof_string

```c
unsigned int db_sizeof_string(const dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:388  def: ~/dev/db/dbmi_base/string.c:65

## db_sqltype_name

```c
const char *db_sqltype_name(int)
```

$GISBASE/include/grass/defs/dbmi.h:348  def: ~/dev/db/dbmi_base/sqltype.c:23

## db_sqltype_to_Ctype

```c
int db_sqltype_to_Ctype(int)
```

$GISBASE/include/grass/defs/dbmi.h:349  def: ~/dev/db/dbmi_base/sqlCtype.c:22

## db_start_driver

```c
dbDriver *db_start_driver(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:350  def: ~/dev/db/dbmi_client/start.c:48

## db_start_driver_open_database

```c
dbDriver *db_start_driver_open_database(const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:351  def: ~/dev/db/dbmi_client/db.c:25

## db_store

```c
char *db_store(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:353  def: ~/dev/db/dbmi_base/alloc.c:26

## db_strip

```c
void db_strip(char *)
```

$GISBASE/include/grass/defs/dbmi.h:354  def: ~/dev/db/dbmi_base/strip.c:23

## db_syserror

```c
void db_syserror(const char *)
```

$GISBASE/include/grass/defs/dbmi.h:355  def: ~/dev/db/dbmi_base/error.c:99

## db_table_exists

```c
int db_table_exists(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/dbmi.h:356  def: ~/dev/db/dbmi_client/table.c:29

## db_table_to_sql

```c
int db_table_to_sql(dbTable *, dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:52  def: ~/dev/db/dbmi_base/table.c:426

## db_test_column_has_default_value

```c
int db_test_column_has_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:357  def: ~/dev/db/dbmi_base/column.c:197

## db_test_column_has_defined_default_value

```c
int db_test_column_has_defined_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:358  def: ~/dev/db/dbmi_base/column.c:210

## db_test_column_has_undefined_default_value

```c
int db_test_column_has_undefined_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:359  def: ~/dev/db/dbmi_base/column.c:223

## db_test_column_null_allowed

```c
int db_test_column_null_allowed(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:360  def: ~/dev/db/dbmi_base/column.c:289

## db_test_column_use_default_value

```c
int db_test_column_use_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:361  def: ~/dev/db/dbmi_base/column.c:256

## db_test_cursor_any_column_flag

```c
int db_test_cursor_any_column_flag(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:362  def: ~/dev/db/dbmi_base/cursor.c:410

## db_test_cursor_any_column_for_update

```c
int db_test_cursor_any_column_for_update(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:363  def: ~/dev/db/dbmi_base/cursor.c:342

## db_test_cursor_column_flag

```c
int db_test_cursor_column_flag(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:364  def: ~/dev/db/dbmi_base/cursor.c:380

## db_test_cursor_column_for_update

```c
int db_test_cursor_column_for_update(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:365  def: ~/dev/db/dbmi_base/cursor.c:329

## db_test_cursor_mode_insensitive

```c
int db_test_cursor_mode_insensitive(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:366  def: ~/dev/db/dbmi_base/cursor.c:259

## db_test_cursor_mode_scroll

```c
int db_test_cursor_mode_scroll(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:367  def: ~/dev/db/dbmi_base/cursor.c:246

## db_test_cursor_type_fetch

```c
int db_test_cursor_type_fetch(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:368  def: ~/dev/db/dbmi_base/cursor.c:141

## db_test_cursor_type_insert

```c
int db_test_cursor_type_insert(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:369  def: ~/dev/db/dbmi_base/cursor.c:168

## db_test_cursor_type_update

```c
int db_test_cursor_type_update(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:370  def: ~/dev/db/dbmi_base/cursor.c:155

## db_test_index_type_unique

```c
int db_test_index_type_unique(dbIndex *)
```

$GISBASE/include/grass/defs/dbmi.h:372  def: ~/dev/db/dbmi_base/index.c:241

## db_test_value_datetime_current

```c
int db_test_value_datetime_current(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:373  def: ~/dev/db/dbmi_base/value.c:303

## db_test_value_isnull

```c
int db_test_value_isnull(dbValue *)
```

$GISBASE/include/grass/defs/dbmi.h:374  def: ~/dev/db/dbmi_base/value.c:24

## db_unset_column_has_default_value

```c
void db_unset_column_has_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:375  def: ~/dev/db/dbmi_base/column.c:184

## db_unset_column_null_allowed

```c
void db_unset_column_null_allowed(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:376  def: ~/dev/db/dbmi_base/column.c:276

## db_unset_column_use_default_value

```c
void db_unset_column_use_default_value(dbColumn *)
```

$GISBASE/include/grass/defs/dbmi.h:377  def: ~/dev/db/dbmi_base/column.c:243

## db_unset_cursor_column_flag

```c
void db_unset_cursor_column_flag(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:378  def: ~/dev/db/dbmi_base/cursor.c:365

## db_unset_cursor_column_for_update

```c
void db_unset_cursor_column_for_update(dbCursor *, int)
```

$GISBASE/include/grass/defs/dbmi.h:379  def: ~/dev/db/dbmi_base/cursor.c:315

## db_unset_cursor_mode

```c
void db_unset_cursor_mode(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:380  def: ~/dev/db/dbmi_base/cursor.c:213

## db_unset_cursor_mode_insensitive

```c
void db_unset_cursor_mode_insensitive(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:381  def: ~/dev/db/dbmi_base/cursor.c:233

## db_unset_cursor_mode_scroll

```c
void db_unset_cursor_mode_scroll(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:382  def: ~/dev/db/dbmi_base/cursor.c:203

## db_unset_error_handler_driver

```c
void db_unset_error_handler_driver(dbDriver *)
```

$GISBASE/include/grass/defs/dbmi.h:314  def: ~/dev/db/dbmi_client/handler.c:46

## db_update

```c
int db_update(dbCursor *)
```

$GISBASE/include/grass/defs/dbmi.h:383  def: ~/dev/db/dbmi_client/c_update.c:23

## db_whoami

```c
const char *db_whoami(void)
```

$GISBASE/include/grass/defs/dbmi.h:385  def: ~/dev/db/dbmi_base/whoami.c:24

## db_zero

```c
void db_zero(void *, int)
```

$GISBASE/include/grass/defs/dbmi.h:386  def: ~/dev/db/dbmi_base/zero.c:21

## db_zero_string

```c
void db_zero_string(dbString *)
```

$GISBASE/include/grass/defs/dbmi.h:387  def: ~/dev/db/dbmi_base/string.c:77

