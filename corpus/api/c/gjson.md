# gjson - `gjson.h`

37 documented prototypes. Header: `$GISBASE/include/grass/gjson.h`.

## G_json_array

```c
extern G_JSON_Array *G_json_array(const G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:63  def: ~/dev/external/parson/gjson.c:185

## G_json_array_append_boolean

```c
extern G_JSON_Status G_json_array_append_boolean(G_JSON_Array *, int)
```

$GISBASE/include/grass/gjson.h:72  def: ~/dev/external/parson/gjson.c:236

## G_json_array_append_null

```c
extern G_JSON_Status G_json_array_append_null(G_JSON_Array *)
```

$GISBASE/include/grass/gjson.h:73  def: ~/dev/external/parson/gjson.c:242

## G_json_array_append_number

```c
extern G_JSON_Status G_json_array_append_number(G_JSON_Array *, double)
```

$GISBASE/include/grass/gjson.h:71  def: ~/dev/external/parson/gjson.c:230

## G_json_array_append_string

```c
extern G_JSON_Status G_json_array_append_string(G_JSON_Array *, const char *)
```

$GISBASE/include/grass/gjson.h:70  def: ~/dev/external/parson/gjson.c:223

## G_json_array_append_value

```c
extern G_JSON_Status G_json_array_append_value(G_JSON_Array *, G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:69  def: ~/dev/external/parson/gjson.c:216

## G_json_array_get_boolean

```c
extern int G_json_array_get_boolean(const G_JSON_Array *, size_t)
```

$GISBASE/include/grass/gjson.h:67  def: ~/dev/external/parson/gjson.c:210

## G_json_array_get_number

```c
extern double G_json_array_get_number(const G_JSON_Array *, size_t)
```

$GISBASE/include/grass/gjson.h:66  def: ~/dev/external/parson/gjson.c:204

## G_json_array_get_string

```c
extern const char *G_json_array_get_string(const G_JSON_Array *, size_t)
```

$GISBASE/include/grass/gjson.h:65  def: ~/dev/external/parson/gjson.c:198

## G_json_array_get_value

```c
extern G_JSON_Value *G_json_array_get_value(const G_JSON_Array *, size_t)
```

$GISBASE/include/grass/gjson.h:64  def: ~/dev/external/parson/gjson.c:191

## G_json_free_serialized_string

```c
extern void G_json_free_serialized_string(char *)
```

$GISBASE/include/grass/gjson.h:78  def: ~/dev/external/parson/gjson.c:266

## G_json_object

```c
extern G_JSON_Object *G_json_object(const G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:33  def: ~/dev/external/parson/gjson.c:62

## G_json_object_dotget_number

```c
extern double G_json_object_dotget_number(G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:60  def: ~/dev/external/parson/gjson.c:173

## G_json_object_dotget_string

```c
extern const char *G_json_object_dotget_string(G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:57  def: ~/dev/external/parson/gjson.c:160

## G_json_object_dotset_null

```c
extern G_JSON_Status G_json_object_dotset_null(G_JSON_Object *object, const char *name)
```

$GISBASE/include/grass/gjson.h:61  def: ~/dev/external/parson/gjson.c:179

## G_json_object_dotset_number

```c
extern G_JSON_Status G_json_object_dotset_number(G_JSON_Object *, const char *, double)
```

$GISBASE/include/grass/gjson.h:58  def: ~/dev/external/parson/gjson.c:166

## G_json_object_dotset_string

```c
extern G_JSON_Status G_json_object_dotset_string(G_JSON_Object *, const char *, const char *)
```

$GISBASE/include/grass/gjson.h:55  def: ~/dev/external/parson/gjson.c:153

## G_json_object_get_array

```c
extern G_JSON_Array *G_json_object_get_array(const G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:36  def: ~/dev/external/parson/gjson.c:76

## G_json_object_get_boolean

```c
extern int G_json_object_get_boolean(const G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:43  def: ~/dev/external/parson/gjson.c:105

## G_json_object_get_number

```c
extern double G_json_object_get_number(const G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:42  def: ~/dev/external/parson/gjson.c:99

## G_json_object_get_object

```c
extern G_JSON_Object *G_json_object_get_object(const G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:34  def: ~/dev/external/parson/gjson.c:68

## G_json_object_get_string

```c
extern const char *G_json_object_get_string(const G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:40  def: ~/dev/external/parson/gjson.c:92

## G_json_object_get_value

```c
extern G_JSON_Value *G_json_object_get_value(const G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:38  def: ~/dev/external/parson/gjson.c:84

## G_json_object_get_wrapping_value

```c
extern G_JSON_Value *G_json_object_get_wrapping_value(const G_JSON_Object *)
```

$GISBASE/include/grass/gjson.h:44  def: ~/dev/external/parson/gjson.c:111

## G_json_object_set_boolean

```c
extern G_JSON_Status G_json_object_set_boolean(G_JSON_Object *, const char *, int)
```

$GISBASE/include/grass/gjson.h:51  def: ~/dev/external/parson/gjson.c:140

## G_json_object_set_null

```c
extern G_JSON_Status G_json_object_set_null(G_JSON_Object *, const char *)
```

$GISBASE/include/grass/gjson.h:53  def: ~/dev/external/parson/gjson.c:147

## G_json_object_set_number

```c
extern G_JSON_Status G_json_object_set_number(G_JSON_Object *, const char *, double)
```

$GISBASE/include/grass/gjson.h:49  def: ~/dev/external/parson/gjson.c:133

## G_json_object_set_string

```c
extern G_JSON_Status G_json_object_set_string(G_JSON_Object *, const char *, const char *)
```

$GISBASE/include/grass/gjson.h:47  def: ~/dev/external/parson/gjson.c:126

## G_json_object_set_value

```c
extern G_JSON_Status G_json_object_set_value(G_JSON_Object *, const char *, G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:45  def: ~/dev/external/parson/gjson.c:118

## G_json_serialize_to_string

```c
extern char *G_json_serialize_to_string(const G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:77  def: ~/dev/external/parson/gjson.c:260

## G_json_serialize_to_string_pretty

```c
extern char *G_json_serialize_to_string_pretty(const G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:76  def: ~/dev/external/parson/gjson.c:254

## G_json_set_float_serialization_format

```c
extern void G_json_set_float_serialization_format(const char *format)
```

$GISBASE/include/grass/gjson.h:75  def: ~/dev/external/parson/gjson.c:248

## G_json_value_free

```c
extern void G_json_value_free(G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:79  def: ~/dev/external/parson/gjson.c:272

## G_json_value_get_object

```c
extern G_JSON_Object *G_json_value_get_object(const G_JSON_Value *)
```

$GISBASE/include/grass/gjson.h:32  def: ~/dev/external/parson/gjson.c:56

## G_json_value_get_type

```c
extern G_JSON_Value_Type G_json_value_get_type(const G_JSON_Value *value)
```

$GISBASE/include/grass/gjson.h:31  def: ~/dev/external/parson/gjson.c:50

## G_json_value_init_array

```c
extern G_JSON_Value *G_json_value_init_array(void)
```

$GISBASE/include/grass/gjson.h:29  def: ~/dev/external/parson/gjson.c:44

## G_json_value_init_object

```c
extern G_JSON_Value *G_json_value_init_object(void)
```

$GISBASE/include/grass/gjson.h:28  def: ~/dev/external/parson/gjson.c:38

