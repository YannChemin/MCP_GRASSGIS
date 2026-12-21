# lib/raster3d - `defs/raster3d.h`

243 documented prototypes. Header: `$GISBASE/include/grass/defs/raster3d.h`.

## Rast3d__compute_cache_size

```c
int Rast3d__compute_cache_size(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:284  def: ~/dev/raster3d/header.c:329

## Rast3d__remove_tile

```c
int Rast3d__remove_tile(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:331  def: ~/dev/raster3d/tileio.c:133

## Rast3d_adjust_region

```c
void Rast3d_adjust_region(RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:211  def: ~/dev/raster3d/region.c:144

## Rast3d_adjust_region_res

```c
void Rast3d_adjust_region_res(RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:215  def: ~/dev/raster3d/region.c:168

## Rast3d_alloc_tiles

```c
void *Rast3d_alloc_tiles(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:325  def: ~/dev/raster3d/tilealloc.c:47

## Rast3d_alloc_tiles_type

```c
void *Rast3d_alloc_tiles_type(RASTER3D_Map *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:324  def: ~/dev/raster3d/tilealloc.c:22

## Rast3d_autolock_off

```c
void Rast3d_autolock_off(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:365  def: ~/dev/raster3d/tileread.c:352

## Rast3d_autolock_on

```c
void Rast3d_autolock_on(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:364  def: ~/dev/raster3d/tileread.c:333

## Rast3d_begin_cycle

```c
int Rast3d_begin_cycle(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:367  def: ~/dev/raster3d/tileread.c:401

## Rast3d_cache_autolock_off

```c
void Rast3d_cache_autolock_off(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:17  def: ~/dev/raster3d/cache1.c:361

## Rast3d_cache_autolock_on

```c
void Rast3d_cache_autolock_on(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:16  def: ~/dev/raster3d/cache1.c:354

## Rast3d_cache_dispose

```c
void Rast3d_cache_dispose(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:6  def: ~/dev/raster3d/cache1.c:63

## Rast3d_cache_elt_ptr

```c
void *Rast3d_cache_elt_ptr(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:23  def: ~/dev/raster3d/cache1.c:468

## Rast3d_cache_flush

```c
int Rast3d_cache_flush(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:20  def: ~/dev/raster3d/cache1.c:422

## Rast3d_cache_flush_all

```c
int Rast3d_cache_flush_all(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:22  def: ~/dev/raster3d/cache1.c:451

## Rast3d_cache_get_elt

```c
int Rast3d_cache_get_elt(RASTER3D_cache *, int, void *)
```

$GISBASE/include/grass/defs/raster3d.h:25  def: ~/dev/raster3d/cache1.c:530

## Rast3d_cache_hash_dispose

```c
void Rast3d_cache_hash_dispose(Rast3d_cache_hash *)
```

$GISBASE/include/grass/defs/raster3d.h:30  def: ~/dev/raster3d/cachehash.c:36

## Rast3d_cache_hash_load_name

```c
void Rast3d_cache_hash_load_name(Rast3d_cache_hash *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:33  def: ~/dev/raster3d/cachehash.c:93

## Rast3d_cache_hash_name2index

```c
int Rast3d_cache_hash_name2index(Rast3d_cache_hash *, int)
```

$GISBASE/include/grass/defs/raster3d.h:34  def: ~/dev/raster3d/cachehash.c:108

## Rast3d_cache_hash_new

```c
void *Rast3d_cache_hash_new(int)
```

$GISBASE/include/grass/defs/raster3d.h:31  def: ~/dev/raster3d/cachehash.c:50

## Rast3d_cache_hash_remove_name

```c
void Rast3d_cache_hash_remove_name(Rast3d_cache_hash *, int)
```

$GISBASE/include/grass/defs/raster3d.h:32  def: ~/dev/raster3d/cachehash.c:76

## Rast3d_cache_hash_reset

```c
void Rast3d_cache_hash_reset(Rast3d_cache_hash *)
```

$GISBASE/include/grass/defs/raster3d.h:29  def: ~/dev/raster3d/cachehash.c:24

## Rast3d_cache_load

```c
int Rast3d_cache_load(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:24  def: ~/dev/raster3d/cache1.c:518

## Rast3d_cache_lock

```c
int Rast3d_cache_lock(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:11  def: ~/dev/raster3d/cache1.c:267

## Rast3d_cache_lock_all

```c
int Rast3d_cache_lock_all(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:15  def: ~/dev/raster3d/cache1.c:341

## Rast3d_cache_lock_intern

```c
void Rast3d_cache_lock_intern(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:12  def: ~/dev/raster3d/cache1.c:292

## Rast3d_cache_new

```c
void *Rast3d_cache_new(int, int, int, write_fn *, void *, read_fn *, void *)
```

$GISBASE/include/grass/defs/raster3d.h:7  def: ~/dev/raster3d/cache1.c:86

## Rast3d_cache_new_read

```c
void *Rast3d_cache_new_read(int, int, int, read_fn *, void *)
```

$GISBASE/include/grass/defs/raster3d.h:10  def: ~/dev/raster3d/cache1.c:161

## Rast3d_cache_put_elt

```c
int Rast3d_cache_put_elt(RASTER3D_cache *, int, const void *)
```

$GISBASE/include/grass/defs/raster3d.h:26  def: ~/dev/raster3d/cache1.c:547

## Rast3d_cache_remove_all

```c
int Rast3d_cache_remove_all(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:21  def: ~/dev/raster3d/cache1.c:434

## Rast3d_cache_remove_elt

```c
int Rast3d_cache_remove_elt(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:19  def: ~/dev/raster3d/cache1.c:410

## Rast3d_cache_reset

```c
void Rast3d_cache_reset(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:5  def: ~/dev/raster3d/cache1.c:31

## Rast3d_cache_set_load_fun

```c
void Rast3d_cache_set_load_fun(RASTER3D_cache *, read_fn *, void *)
```

$GISBASE/include/grass/defs/raster3d.h:9  def: ~/dev/raster3d/cache1.c:151

## Rast3d_cache_set_min_unlock

```c
void Rast3d_cache_set_min_unlock(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:18  def: ~/dev/raster3d/cache1.c:368

## Rast3d_cache_set_remove_fun

```c
void Rast3d_cache_set_remove_fun(RASTER3D_cache *, write_fn *, void *)
```

$GISBASE/include/grass/defs/raster3d.h:8  def: ~/dev/raster3d/cache1.c:141

## Rast3d_cache_size_encode

```c
int Rast3d_cache_size_encode(int, int)
```

$GISBASE/include/grass/defs/raster3d.h:283  def: ~/dev/raster3d/header.c:314

## Rast3d_cache_unlock

```c
int Rast3d_cache_unlock(RASTER3D_cache *, int)
```

$GISBASE/include/grass/defs/raster3d.h:13  def: ~/dev/raster3d/cache1.c:303

## Rast3d_cache_unlock_all

```c
int Rast3d_cache_unlock_all(RASTER3D_cache *)
```

$GISBASE/include/grass/defs/raster3d.h:14  def: ~/dev/raster3d/cache1.c:324

## Rast3d_change_precision

```c
void Rast3d_change_precision(void *, int, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:37  def: ~/dev/raster3d/changeprecision.c:21

## Rast3d_change_type

```c
void Rast3d_change_type(void *, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:40  def: ~/dev/raster3d/changetype.c:21

## Rast3d_close

```c
int Rast3d_close(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:70  def: ~/dev/raster3d/close.c:150

## Rast3d_compare_files

```c
void Rast3d_compare_files(const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:43  def: ~/dev/raster3d/filecompare.c:376

## Rast3d_compute_clipped_tile_dimensions

```c
int Rast3d_compute_clipped_tile_dimensions(RASTER3D_Map *, int, int *, int *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:350  def: ~/dev/raster3d/tilemath.c:243

## Rast3d_compute_optimal_tile_dimension

```c
void Rast3d_compute_optimal_tile_dimension(RASTER3D_Region *, int, int *, int *, int *, int)
```

$GISBASE/include/grass/defs/raster3d.h:337  def: ~/dev/raster3d/tilemath.c:306

## Rast3d_coord2location

```c
void Rast3d_coord2location(RASTER3D_Region *, double, double, double, double *, double *, double *)
```

$GISBASE/include/grass/defs/raster3d.h:226  def: ~/dev/raster3d/region.c:374

## Rast3d_coord2tile_coord

```c
void Rast3d_coord2tile_coord(RASTER3D_Map *, int, int, int, int *, int *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:344  def: ~/dev/raster3d/tilemath.c:124

## Rast3d_coord2tile_index

```c
void Rast3d_coord2tile_index(RASTER3D_Map *, int, int, int, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:346  def: ~/dev/raster3d/tilemath.c:152

## Rast3d_coord_in_range

```c
int Rast3d_coord_in_range(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:347  def: ~/dev/raster3d/tilemath.c:178

## Rast3d_copy_double2Float

```c
void Rast3d_copy_double2Float(const double *, int, float *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:172  def: ~/dev/raster3d/misc.c:36

## Rast3d_copy_float2Double

```c
void Rast3d_copy_float2Double(const float *, int, double *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:171  def: ~/dev/raster3d/misc.c:22

## Rast3d_copy_from_xdr

```c
int Rast3d_copy_from_xdr(int, void *)
```

$GISBASE/include/grass/defs/raster3d.h:114  def: ~/dev/raster3d/fpxdr.c:223

## Rast3d_copy_to_xdr

```c
int Rast3d_copy_to_xdr(const void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:112  def: ~/dev/raster3d/fpxdr.c:141

## Rast3d_copy_values

```c
void Rast3d_copy_values(const void *, int, int, void *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:173  def: ~/dev/raster3d/misc.c:50

## Rast3d_dispose_cache

```c
int Rast3d_dispose_cache(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:62  def: ~/dev/raster3d/cache.c:249

## Rast3d_end_cycle

```c
int Rast3d_end_cycle(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:368  def: ~/dev/raster3d/tileread.c:423

## Rast3d_error

```c
void Rast3d_error(const char *, ...) __attribute__((format(printf, 1, 2)))
```

$GISBASE/include/grass/defs/raster3d.h:101  def: ~/dev/raster3d/error.c:65

## Rast3d_extern_length

```c
int Rast3d_extern_length(int)
```

$GISBASE/include/grass/defs/raster3d.h:175  def: ~/dev/raster3d/misc.c:87

## Rast3d_extract2d_region

```c
void Rast3d_extract2d_region(RASTER3D_Region *, struct Cell_head *)
```

$GISBASE/include/grass/defs/raster3d.h:216  def: ~/dev/raster3d/region.c:18

## Rast3d_extract_z_slice

```c
int Rast3d_extract_z_slice(const char *, const char *, int, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:385  def: ~/dev/raster3d/slice.c:40

## Rast3d_fatal_error

```c
void Rast3d_fatal_error(const char *, ...) __attribute__((format(printf, 1, 2))) __attribute__((noreturn))
```

$GISBASE/include/grass/defs/raster3d.h:98  def: ~/dev/raster3d/error.c:48

## Rast3d_fatal_error_noargs

```c
void Rast3d_fatal_error_noargs(const char *) __attribute__((noreturn))
```

$GISBASE/include/grass/defs/raster3d.h:100  def: ~/dev/raster3d/error.c:60

## Rast3d_file_type_map

```c
int Rast3d_file_type_map(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:299  def: ~/dev/raster3d/headerinfo.c:263

## Rast3d_filename

```c
void Rast3d_filename(char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:47  def: ~/dev/raster3d/filename.c:9

## Rast3d_fill_header

```c
int Rast3d_fill_header(RASTER3D_Map *, int, int, int, int, int, int, int, int, int, int, int, int, int, int, int, int, double, double, double, double, double, double, int, int, int, double, double, double, char *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:285  def: ~/dev/raster3d/header.c:368

## Rast3d_flush_all_tiles

```c
int Rast3d_flush_all_tiles(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:63  def: ~/dev/raster3d/cache.c:283

## Rast3d_flush_index

```c
int Rast3d_flush_index(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:312  def: ~/dev/raster3d/index.c:91

## Rast3d_flush_tile

```c
int Rast3d_flush_tile(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:374  def: ~/dev/raster3d/tilewrite.c:258

## Rast3d_flush_tile_cube

```c
int Rast3d_flush_tile_cube(RASTER3D_Map *, int, int, int, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:375  def: ~/dev/raster3d/tilewrite.c:302

## Rast3d_flush_tiles_in_cube

```c
int Rast3d_flush_tiles_in_cube(RASTER3D_Map *, int, int, int, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:376  def: ~/dev/raster3d/tilewrite.c:347

## Rast3d_fpcompress_dissect_xdr_double

```c
void Rast3d_fpcompress_dissect_xdr_double(unsigned char *)
```

$GISBASE/include/grass/defs/raster3d.h:51  def: ~/dev/raster3d/fpcompress.c:31

## Rast3d_fpcompress_print_binary

```c
void Rast3d_fpcompress_print_binary(char *, int)
```

$GISBASE/include/grass/defs/raster3d.h:50  def: ~/dev/raster3d/fpcompress.c:16

## Rast3d_fpcompress_read_xdr_nums

```c
int Rast3d_fpcompress_read_xdr_nums(int, char *, int, int, int, char *, int)
```

$GISBASE/include/grass/defs/raster3d.h:53  def: ~/dev/raster3d/fpcompress.c:716

## Rast3d_fpcompress_write_xdr_nums

```c
int Rast3d_fpcompress_write_xdr_nums(int, char *, int, int, char *, int)
```

$GISBASE/include/grass/defs/raster3d.h:52  def: ~/dev/raster3d/fpcompress.c:685

## Rast3d_free

```c
void Rast3d_free(void *)
```

$GISBASE/include/grass/defs/raster3d.h:58  def: ~/dev/raster3d/alloc.c:63

## Rast3d_free_tiles

```c
void Rast3d_free_tiles(void *)
```

$GISBASE/include/grass/defs/raster3d.h:326  def: ~/dev/raster3d/tilealloc.c:70

## Rast3d_g3d_type2cell_type

```c
int Rast3d_g3d_type2cell_type(int)
```

$GISBASE/include/grass/defs/raster3d.h:170  def: ~/dev/raster3d/misc.c:13

## Rast3d_get_aligned_volume

```c
void Rast3d_get_aligned_volume(void *, double, double, double, double, double, double, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:244  def: ~/dev/raster3d/volume.c:180

## Rast3d_get_block

```c
void Rast3d_get_block(RASTER3D_Map *, int, int, int, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:269  def: ~/dev/raster3d/getblock.c:105

## Rast3d_get_block_nocache

```c
void Rast3d_get_block_nocache(RASTER3D_Map *, int, int, int, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:267  def: ~/dev/raster3d/getblock.c:11

## Rast3d_get_cache_limit

```c
int Rast3d_get_cache_limit(void)
```

$GISBASE/include/grass/defs/raster3d.h:83  def: ~/dev/raster3d/defaults.c:184

## Rast3d_get_cache_size

```c
int Rast3d_get_cache_size(void)
```

$GISBASE/include/grass/defs/raster3d.h:81  def: ~/dev/raster3d/defaults.c:156

## Rast3d_get_compression_mode

```c
void Rast3d_get_compression_mode(int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:79  def: ~/dev/raster3d/defaults.c:125

## Rast3d_get_coords_map

```c
void Rast3d_get_coords_map(RASTER3D_Map *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:290  def: ~/dev/raster3d/headerinfo.c:17

## Rast3d_get_coords_map_window

```c
void Rast3d_get_coords_map_window(RASTER3D_Map *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:291  def: ~/dev/raster3d/headerinfo.c:26

## Rast3d_get_double

```c
double Rast3d_get_double(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:252  def: ~/dev/raster3d/getvalue.c:65

## Rast3d_get_double_region

```c
double Rast3d_get_double_region(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:333  def: ~/dev/raster3d/getvalue.c:201

## Rast3d_get_file_type

```c
int Rast3d_get_file_type(void)
```

$GISBASE/include/grass/defs/raster3d.h:85  def: ~/dev/raster3d/defaults.c:212

## Rast3d_get_float

```c
float Rast3d_get_float(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:251  def: ~/dev/raster3d/getvalue.c:42

## Rast3d_get_float_region

```c
float Rast3d_get_float_region(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:332  def: ~/dev/raster3d/getvalue.c:159

## Rast3d_get_nearest_neighbor_fun_ptr

```c
void Rast3d_get_nearest_neighbor_fun_ptr(void (**)(RASTER3D_Map *, int, int, int, void *, int))
```

$GISBASE/include/grass/defs/raster3d.h:235  def: ~/dev/raster3d/resample.c:88

## Rast3d_get_nof_tiles_map

```c
void Rast3d_get_nof_tiles_map(RASTER3D_Map *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:292  def: ~/dev/raster3d/headerinfo.c:48

## Rast3d_get_region_map

```c
void Rast3d_get_region_map(RASTER3D_Map *, double *, double *, double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/raster3d.h:293  def: ~/dev/raster3d/headerinfo.c:71

## Rast3d_get_region_struct_map

```c
void Rast3d_get_region_struct_map(RASTER3D_Map *, RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:303  def: ~/dev/raster3d/headerinfo.c:108

## Rast3d_get_region_value

```c
void Rast3d_get_region_value(RASTER3D_Map *, double, double, double, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:209  def: ~/dev/raster3d/getvalue.c:126

## Rast3d_get_resampling_fun

```c
void Rast3d_get_resampling_fun(RASTER3D_Map *, void (**)(RASTER3D_Map *, int, int, int, void *, int))
```

$GISBASE/include/grass/defs/raster3d.h:232  def: ~/dev/raster3d/resample.c:70

## Rast3d_get_standard3d_params

```c
int Rast3d_get_standard3d_params(int *, int *, int *, int *, int *, int *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:194  def: ~/dev/raster3d/param.c:53

## Rast3d_get_tile_dimension

```c
void Rast3d_get_tile_dimension(int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:87  def: ~/dev/raster3d/defaults.c:252

## Rast3d_get_tile_dimensions_map

```c
void Rast3d_get_tile_dimensions_map(RASTER3D_Map *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:297  def: ~/dev/raster3d/headerinfo.c:133

## Rast3d_get_tile_ptr

```c
void *Rast3d_get_tile_ptr(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:329  def: ~/dev/raster3d/tileio.c:78

## Rast3d_get_unit

```c
const char *Rast3d_get_unit(RASTER3D_Map *map)
```

$GISBASE/include/grass/defs/raster3d.h:304  def: ~/dev/raster3d/headerinfo.c:213

## Rast3d_get_value

```c
void Rast3d_get_value(RASTER3D_Map *, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:250  def: ~/dev/raster3d/getvalue.c:21

## Rast3d_get_value_region

```c
void Rast3d_get_value_region(RASTER3D_Map *, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:334  def: ~/dev/raster3d/getvalue.c:249

## Rast3d_get_vertical_unit

```c
const char *Rast3d_get_vertical_unit(RASTER3D_Map *map)
```

$GISBASE/include/grass/defs/raster3d.h:306  def: ~/dev/raster3d/headerinfo.c:248

## Rast3d_get_vertical_unit2

```c
int Rast3d_get_vertical_unit2(RASTER3D_Map *map)
```

$GISBASE/include/grass/defs/raster3d.h:305  def: ~/dev/raster3d/headerinfo.c:231

## Rast3d_get_volume

```c
void Rast3d_get_volume(void *, double, double, double, double, double, double, double, double, double, double, double, double, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:241  def: ~/dev/raster3d/volume.c:134

## Rast3d_get_volume_a

```c
void Rast3d_get_volume_a(void *, double[2][2][2][3], int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:239  def: ~/dev/raster3d/volume.c:44

## Rast3d_get_window

```c
void Rast3d_get_window(RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:259  def: ~/dev/raster3d/window.c:55

## Rast3d_get_window_map

```c
void Rast3d_get_window_map(RASTER3D_Map *, double *, double *, double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/raster3d.h:295  def: ~/dev/raster3d/headerinfo.c:85

## Rast3d_get_window_params

```c
char *Rast3d_get_window_params(void)
```

$GISBASE/include/grass/defs/raster3d.h:197  def: ~/dev/raster3d/param.c:133

## Rast3d_get_window_value

```c
void Rast3d_get_window_value(RASTER3D_Map *, double, double, double, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:253  def: ~/dev/raster3d/getvalue.c:91

## Rast3d_gradient_double

```c
void Rast3d_gradient_double(RASTER3D_Array_double *, double *, RASTER3D_Array_double *, RASTER3D_Array_double *, RASTER3D_Array_double *)
```

$GISBASE/include/grass/defs/raster3d.h:117  def: ~/dev/raster3d/gradient.c:31

## Rast3d_incorporate2d_region

```c
void Rast3d_incorporate2d_region(struct Cell_head *, RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:213  def: ~/dev/raster3d/region.c:83

## Rast3d_init_cache

```c
int Rast3d_init_cache(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:61  def: ~/dev/raster3d/cache.c:221

## Rast3d_init_copy_from_xdr

```c
int Rast3d_init_copy_from_xdr(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:113  def: ~/dev/raster3d/fpxdr.c:184

## Rast3d_init_copy_to_xdr

```c
int Rast3d_init_copy_to_xdr(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:111  def: ~/dev/raster3d/fpxdr.c:102

## Rast3d_init_defaults

```c
void Rast3d_init_defaults(void)
```

$GISBASE/include/grass/defs/raster3d.h:89  def: ~/dev/raster3d/defaults.c:282

## Rast3d_init_fp_xdr

```c
int Rast3d_init_fp_xdr(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:110

## Rast3d_init_index

```c
int Rast3d_init_index(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:313  def: ~/dev/raster3d/index.c:157

## Rast3d_is_masked

```c
int Rast3d_is_masked(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:152  def: ~/dev/raster3d/mask.c:172

## Rast3d_is_null_value_num

```c
int Rast3d_is_null_value_num(const void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:178  def: ~/dev/raster3d/null.c:12

## Rast3d_is_valid_location

```c
int Rast3d_is_valid_location(RASTER3D_Region *, double, double, double)
```

$GISBASE/include/grass/defs/raster3d.h:219  def: ~/dev/raster3d/region.c:249

## Rast3d_is_xdr_null_double

```c
int Rast3d_is_xdr_null_double(const double *)
```

$GISBASE/include/grass/defs/raster3d.h:106  def: ~/dev/raster3d/fpxdr.c:31

## Rast3d_is_xdr_null_float

```c
int Rast3d_is_xdr_null_float(const float *)
```

$GISBASE/include/grass/defs/raster3d.h:105  def: ~/dev/raster3d/fpxdr.c:24

## Rast3d_is_xdr_null_num

```c
int Rast3d_is_xdr_null_num(const void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:104  def: ~/dev/raster3d/fpxdr.c:13

## Rast3d_key_get_double

```c
int Rast3d_key_get_double(struct Key_Value *, const char *, double *)
```

$GISBASE/include/grass/defs/raster3d.h:131  def: ~/dev/raster3d/keys.c:27

## Rast3d_key_get_int

```c
int Rast3d_key_get_int(struct Key_Value *, const char *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:130  def: ~/dev/raster3d/keys.c:7

## Rast3d_key_get_string

```c
int Rast3d_key_get_string(struct Key_Value *, const char *, char **)
```

$GISBASE/include/grass/defs/raster3d.h:132  def: ~/dev/raster3d/keys.c:48

## Rast3d_key_get_value

```c
int Rast3d_key_get_value(struct Key_Value *, const char *, char *, char *, int, int, int *)
```

$GISBASE/include/grass/defs/raster3d.h:133  def: ~/dev/raster3d/keys.c:66

## Rast3d_key_set_double

```c
int Rast3d_key_set_double(struct Key_Value *, const char *, const double *)
```

$GISBASE/include/grass/defs/raster3d.h:136  def: ~/dev/raster3d/keys.c:104

## Rast3d_key_set_int

```c
int Rast3d_key_set_int(struct Key_Value *, const char *, const int *)
```

$GISBASE/include/grass/defs/raster3d.h:135  def: ~/dev/raster3d/keys.c:93

## Rast3d_key_set_string

```c
int Rast3d_key_set_string(struct Key_Value *, const char *, char *const *)
```

$GISBASE/include/grass/defs/raster3d.h:137  def: ~/dev/raster3d/keys.c:116

## Rast3d_key_set_value

```c
int Rast3d_key_set_value(struct Key_Value *, const char *, const char *, const char *, int, int, const int *)
```

$GISBASE/include/grass/defs/raster3d.h:138  def: ~/dev/raster3d/keys.c:125

## Rast3d_length

```c
int Rast3d_length(int)
```

$GISBASE/include/grass/defs/raster3d.h:174  def: ~/dev/raster3d/misc.c:75

## Rast3d_location2coord

```c
void Rast3d_location2coord(RASTER3D_Region *, double, double, double, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:220  def: ~/dev/raster3d/region.c:275

## Rast3d_location2coord2

```c
void Rast3d_location2coord2(RASTER3D_Region *, double, double, double, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:224  def: ~/dev/raster3d/region.c:330

## Rast3d_location2coord_double

```c
void Rast3d_location2coord_double(RASTER3D_Region *, double, double, double, double *, double *, double *)
```

$GISBASE/include/grass/defs/raster3d.h:222  def: ~/dev/raster3d/region.c:305

## Rast3d_lock_tile

```c
int Rast3d_lock_tile(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:361  def: ~/dev/raster3d/tileread.c:258

## Rast3d_long_decode

```c
void Rast3d_long_decode(unsigned char *, long *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:142  def: ~/dev/raster3d/long.c:35

## Rast3d_long_encode

```c
int Rast3d_long_encode(long *, unsigned char *, int)
```

$GISBASE/include/grass/defs/raster3d.h:141  def: ~/dev/raster3d/long.c:5

## Rast3d_make_aligned_volume_file

```c
void Rast3d_make_aligned_volume_file(void *, const char *, double, double, double, double, double, double, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:246  def: ~/dev/raster3d/volume.c:194

## Rast3d_make_mapset_map_directory

```c
void Rast3d_make_mapset_map_directory(const char *)
```

$GISBASE/include/grass/defs/raster3d.h:145  def: ~/dev/raster3d/mapset.c:9

## Rast3d_malloc

```c
void *Rast3d_malloc(int)
```

$GISBASE/include/grass/defs/raster3d.h:56  def: ~/dev/raster3d/alloc.c:20

## Rast3d_mask_close

```c
int Rast3d_mask_close(void)
```

$GISBASE/include/grass/defs/raster3d.h:148  def: ~/dev/raster3d/mask.c:37

## Rast3d_mask_d_select

```c
int Rast3d_mask_d_select(DCELL *, d_Mask *)
```

$GISBASE/include/grass/defs/raster3d.h:165  def: ~/dev/raster3d/maskfn.c:42

## Rast3d_mask_double

```c
void Rast3d_mask_double(RASTER3D_Map *, int, int, int, double *)
```

$GISBASE/include/grass/defs/raster3d.h:155  def: ~/dev/raster3d/mask.c:241

## Rast3d_mask_file

```c
const char *Rast3d_mask_file(void)
```

$GISBASE/include/grass/defs/raster3d.h:161  def: ~/dev/raster3d/mask.c:378

## Rast3d_mask_file_exists

```c
int Rast3d_mask_file_exists(void)
```

$GISBASE/include/grass/defs/raster3d.h:149  def: ~/dev/raster3d/mask.c:63

## Rast3d_mask_float

```c
void Rast3d_mask_float(RASTER3D_Map *, int, int, int, float *)
```

$GISBASE/include/grass/defs/raster3d.h:154  def: ~/dev/raster3d/mask.c:220

## Rast3d_mask_is_off

```c
int Rast3d_mask_is_off(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:160  def: ~/dev/raster3d/mask.c:366

## Rast3d_mask_is_on

```c
int Rast3d_mask_is_on(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:159  def: ~/dev/raster3d/mask.c:353

## Rast3d_mask_map_exists

```c
int Rast3d_mask_map_exists(void)
```

$GISBASE/include/grass/defs/raster3d.h:162  def: ~/dev/raster3d/mask.c:390

## Rast3d_mask_match_d_interval

```c
DCELL Rast3d_mask_match_d_interval(DCELL, d_Interval *)
```

$GISBASE/include/grass/defs/raster3d.h:166  def: ~/dev/raster3d/maskfn.c:55

## Rast3d_mask_num

```c
void Rast3d_mask_num(RASTER3D_Map *, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:153  def: ~/dev/raster3d/mask.c:198

## Rast3d_mask_off

```c
void Rast3d_mask_off(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:158  def: ~/dev/raster3d/mask.c:339

## Rast3d_mask_on

```c
void Rast3d_mask_on(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:157  def: ~/dev/raster3d/mask.c:324

## Rast3d_mask_open_old

```c
int Rast3d_mask_open_old(void)
```

$GISBASE/include/grass/defs/raster3d.h:150  def: ~/dev/raster3d/mask.c:73

## Rast3d_mask_reopen

```c
int Rast3d_mask_reopen(int)
```

$GISBASE/include/grass/defs/raster3d.h:151  def: ~/dev/raster3d/mask.c:135

## Rast3d_mask_tile

```c
void Rast3d_mask_tile(RASTER3D_Map *, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:156  def: ~/dev/raster3d/mask.c:266

## Rast3d_min_unlocked

```c
void Rast3d_min_unlocked(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:366  def: ~/dev/raster3d/tileread.c:380

## Rast3d_nearest_neighbor

```c
void Rast3d_nearest_neighbor(RASTER3D_Map *, int, int, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:229  def: ~/dev/raster3d/resample.c:22

## Rast3d_open_cell_new

```c
void *Rast3d_open_cell_new(const char *, int, int, RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:188  def: ~/dev/raster3d/open.c:210

## Rast3d_open_cell_old

```c
void *Rast3d_open_cell_old(const char *, const char *, RASTER3D_Region *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:186  def: ~/dev/raster3d/open.c:82

## Rast3d_open_cell_old_no_header

```c
void *Rast3d_open_cell_old_no_header(const char *, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:185  def: ~/dev/raster3d/open.c:15

## Rast3d_open_new_opt_tile_size

```c
void *Rast3d_open_new_opt_tile_size(const char *, int, RASTER3D_Region *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:189  def: ~/dev/raster3d/open2.c:95

## Rast3d_open_new_param

```c
void *Rast3d_open_new_param(const char *, int, int, RASTER3D_Region *, int, int, int, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:182  def: ~/dev/raster3d/open2.c:41

## Rast3d_parse_vallist

```c
void Rast3d_parse_vallist(char **, d_Mask **)
```

$GISBASE/include/grass/defs/raster3d.h:167  def: ~/dev/raster3d/maskfn.c:97

## Rast3d_print_error

```c
void Rast3d_print_error(const char *)
```

$GISBASE/include/grass/defs/raster3d.h:97  def: ~/dev/raster3d/error.c:32

## Rast3d_print_header

```c
void Rast3d_print_header(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:302  def: ~/dev/raster3d/headerinfo.c:306

## Rast3d_put_double

```c
int Rast3d_put_double(RASTER3D_Map *, int, int, int, double)
```

$GISBASE/include/grass/defs/raster3d.h:378  def: ~/dev/raster3d/putvalue.c:51

## Rast3d_put_float

```c
int Rast3d_put_float(RASTER3D_Map *, int, int, int, float)
```

$GISBASE/include/grass/defs/raster3d.h:377  def: ~/dev/raster3d/putvalue.c:17

## Rast3d_put_value

```c
int Rast3d_put_value(RASTER3D_Map *, int, int, int, const void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:379  def: ~/dev/raster3d/putvalue.c:89

## Rast3d_range_init

```c
int Rast3d_range_init(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:206  def: ~/dev/raster3d/range.c:202

## Rast3d_range_load

```c
int Rast3d_range_load(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:203  def: ~/dev/raster3d/range.c:109

## Rast3d_range_min_max

```c
void Rast3d_range_min_max(RASTER3D_Map *, double *, double *)
```

$GISBASE/include/grass/defs/raster3d.h:204  def: ~/dev/raster3d/range.c:130

## Rast3d_range_update_from_tile

```c
void Rast3d_range_update_from_tile(RASTER3D_Map *, const void *, int, int, int, int, int, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:200  def: ~/dev/raster3d/range.c:14

## Rast3d_range_write

```c
int Rast3d_range_write(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:205  def: ~/dev/raster3d/range.c:185

## Rast3d_read_cats

```c
int Rast3d_read_cats(const char *, const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster3d.h:67

## Rast3d_read_colors

```c
int Rast3d_read_colors(const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/raster3d.h:74

## Rast3d_read_doubles

```c
int Rast3d_read_doubles(int, int, double *, int)
```

$GISBASE/include/grass/defs/raster3d.h:93  def: ~/dev/raster3d/doubleio.c:53

## Rast3d_read_header

```c
int Rast3d_read_header(RASTER3D_Map *, int *, int *, double *, double *, double *, double *, double *, double *, int *, int *, int *, double *, double *, double *, int *, int *, int *, int *, int *, int *, int *, int *, int *, int *, int *, char **, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:273  def: ~/dev/raster3d/header.c:197

## Rast3d_read_history

```c
int Rast3d_read_history(const char *, const char *, struct History *)
```

$GISBASE/include/grass/defs/raster3d.h:123  def: ~/dev/raster3d/history.c:62

## Rast3d_read_ints

```c
int Rast3d_read_ints(int, int, int *, int)
```

$GISBASE/include/grass/defs/raster3d.h:127  def: ~/dev/raster3d/intio.c:52

## Rast3d_read_range

```c
int Rast3d_read_range(const char *, const char *, struct FPRange *)
```

$GISBASE/include/grass/defs/raster3d.h:202

## Rast3d_read_region_map

```c
int Rast3d_read_region_map(const char *, const char *, RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:218  def: ~/dev/raster3d/region.c:219

## Rast3d_read_tile

```c
int Rast3d_read_tile(RASTER3D_Map *, int, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:358  def: ~/dev/raster3d/tileread.c:150

## Rast3d_read_tile_double

```c
int Rast3d_read_tile_double(RASTER3D_Map *, int, void *)
```

$GISBASE/include/grass/defs/raster3d.h:360  def: ~/dev/raster3d/tileread.c:230

## Rast3d_read_tile_float

```c
int Rast3d_read_tile_float(RASTER3D_Map *, int, void *)
```

$GISBASE/include/grass/defs/raster3d.h:359  def: ~/dev/raster3d/tileread.c:208

## Rast3d_read_window

```c
int Rast3d_read_window(RASTER3D_Region *, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:263  def: ~/dev/raster3d/windowio.c:132

## Rast3d_realloc

```c
void *Rast3d_realloc(void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:57  def: ~/dev/raster3d/alloc.c:44

## Rast3d_region_copy

```c
void Rast3d_region_copy(RASTER3D_Region *, RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:212  def: ~/dev/raster3d/region.c:196

## Rast3d_region_from_to_cell_head

```c
void Rast3d_region_from_to_cell_head(struct Cell_head *, RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:214  def: ~/dev/raster3d/region.c:111

## Rast3d_region_to_cell_head

```c
void Rast3d_region_to_cell_head(RASTER3D_Region *, struct Cell_head *)
```

$GISBASE/include/grass/defs/raster3d.h:217  def: ~/dev/raster3d/region.c:45

## Rast3d_remove_color

```c
int Rast3d_remove_color(const char *)
```

$GISBASE/include/grass/defs/raster3d.h:73

## Rast3d_retile

```c
void Rast3d_retile(void *, const char *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:316  def: ~/dev/raster3d/retile.c:77

## Rast3d_rewrite_header

```c
int Rast3d_rewrite_header(RASTER3D_Map *map)
```

$GISBASE/include/grass/defs/raster3d.h:282  def: ~/dev/raster3d/header.c:271

## Rast3d_rle_count_only

```c
int Rast3d_rle_count_only(char *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:319  def: ~/dev/raster3d/rle.c:141

## Rast3d_rle_decode

```c
void Rast3d_rle_decode(char *, char *, int, int, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:321  def: ~/dev/raster3d/rle.c:236

## Rast3d_rle_encode

```c
void Rast3d_rle_encode(char *, char *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:320  def: ~/dev/raster3d/rle.c:184

## Rast3d_set_cache_limit

```c
void Rast3d_set_cache_limit(int)
```

$GISBASE/include/grass/defs/raster3d.h:82  def: ~/dev/raster3d/defaults.c:169

## Rast3d_set_cache_size

```c
void Rast3d_set_cache_size(int)
```

$GISBASE/include/grass/defs/raster3d.h:80  def: ~/dev/raster3d/defaults.c:141

## Rast3d_set_compression_mode

```c
void Rast3d_set_compression_mode(int, int)
```

$GISBASE/include/grass/defs/raster3d.h:78  def: ~/dev/raster3d/defaults.c:93

## Rast3d_set_error_fun

```c
void Rast3d_set_error_fun(void (*)(const char *))
```

$GISBASE/include/grass/defs/raster3d.h:88  def: ~/dev/raster3d/defaults.c:267

## Rast3d_set_file_type

```c
void Rast3d_set_file_type(int)
```

$GISBASE/include/grass/defs/raster3d.h:84  def: ~/dev/raster3d/defaults.c:197

## Rast3d_set_null_tile

```c
void Rast3d_set_null_tile(RASTER3D_Map *, void *)
```

$GISBASE/include/grass/defs/raster3d.h:355  def: ~/dev/raster3d/tilenull.c:38

## Rast3d_set_null_tile_type

```c
void Rast3d_set_null_tile_type(RASTER3D_Map *, void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:354  def: ~/dev/raster3d/tilenull.c:21

## Rast3d_set_null_value

```c
void Rast3d_set_null_value(void *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:179  def: ~/dev/raster3d/null.c:33

## Rast3d_set_resampling_fun

```c
void Rast3d_set_resampling_fun(RASTER3D_Map *, void (*)(RASTER3D_Map *, int, int, int, void *, int))
```

$GISBASE/include/grass/defs/raster3d.h:230  def: ~/dev/raster3d/resample.c:52

## Rast3d_set_standard3d_input_params

```c
void Rast3d_set_standard3d_input_params(void)
```

$GISBASE/include/grass/defs/raster3d.h:193  def: ~/dev/raster3d/param.c:38

## Rast3d_set_tile_dimension

```c
void Rast3d_set_tile_dimension(int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:86  def: ~/dev/raster3d/defaults.c:227

## Rast3d_set_unit

```c
void Rast3d_set_unit(RASTER3D_Map *map, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:307  def: ~/dev/raster3d/headerinfo.c:166

## Rast3d_set_vertical_unit

```c
void Rast3d_set_vertical_unit(RASTER3D_Map *map, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:308  def: ~/dev/raster3d/headerinfo.c:198

## Rast3d_set_vertical_unit2

```c
void Rast3d_set_vertical_unit2(RASTER3D_Map *map, int)
```

$GISBASE/include/grass/defs/raster3d.h:309  def: ~/dev/raster3d/headerinfo.c:182

## Rast3d_set_window

```c
void Rast3d_set_window(RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:257  def: ~/dev/raster3d/window.c:39

## Rast3d_set_window_map

```c
void Rast3d_set_window_map(RASTER3D_Map *, RASTER3D_Region *)
```

$GISBASE/include/grass/defs/raster3d.h:258  def: ~/dev/raster3d/window.c:22

## Rast3d_set_window_params

```c
void Rast3d_set_window_params(void)
```

$GISBASE/include/grass/defs/raster3d.h:196  def: ~/dev/raster3d/param.c:120

## Rast3d_set_xdr_null_double

```c
void Rast3d_set_xdr_null_double(double *)
```

$GISBASE/include/grass/defs/raster3d.h:108  def: ~/dev/raster3d/fpxdr.c:49

## Rast3d_set_xdr_null_float

```c
void Rast3d_set_xdr_null_float(float *)
```

$GISBASE/include/grass/defs/raster3d.h:109  def: ~/dev/raster3d/fpxdr.c:56

## Rast3d_set_xdr_null_num

```c
void Rast3d_set_xdr_null_num(void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:107  def: ~/dev/raster3d/fpxdr.c:38

## Rast3d_skip_error

```c
void Rast3d_skip_error(const char *)
```

$GISBASE/include/grass/defs/raster3d.h:96  def: ~/dev/raster3d/error.c:19

## Rast3d_tile2tile_index

```c
int Rast3d_tile2tile_index(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:340  def: ~/dev/raster3d/tilemath.c:47

## Rast3d_tile_coord_origin

```c
void Rast3d_tile_coord_origin(RASTER3D_Map *, int, int, int, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:341  def: ~/dev/raster3d/tilemath.c:70

## Rast3d_tile_in_range

```c
int Rast3d_tile_in_range(RASTER3D_Map *, int, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:349  def: ~/dev/raster3d/tilemath.c:216

## Rast3d_tile_index2tile

```c
void Rast3d_tile_index2tile(RASTER3D_Map *, int, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:339  def: ~/dev/raster3d/tilemath.c:22

## Rast3d_tile_index_in_range

```c
int Rast3d_tile_index_in_range(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:348  def: ~/dev/raster3d/tilemath.c:196

## Rast3d_tile_index_origin

```c
void Rast3d_tile_index_origin(RASTER3D_Map *, int, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster3d.h:343  def: ~/dev/raster3d/tilemath.c:93

## Rast3d_tile_load

```c
int Rast3d_tile_load(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:330  def: ~/dev/raster3d/tileio.c:121

## Rast3d_tile_precision_map

```c
int Rast3d_tile_precision_map(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:300  def: ~/dev/raster3d/headerinfo.c:278

## Rast3d_tile_type_map

```c
int Rast3d_tile_type_map(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:298  def: ~/dev/raster3d/headerinfo.c:150

## Rast3d_tile_use_cache_map

```c
int Rast3d_tile_use_cache_map(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:301  def: ~/dev/raster3d/headerinfo.c:293

## Rast3d_unlock_all

```c
int Rast3d_unlock_all(RASTER3D_Map *)
```

$GISBASE/include/grass/defs/raster3d.h:363  def: ~/dev/raster3d/tileread.c:309

## Rast3d_unlock_tile

```c
int Rast3d_unlock_tile(RASTER3D_Map *, int)
```

$GISBASE/include/grass/defs/raster3d.h:362  def: ~/dev/raster3d/tileread.c:284

## Rast3d_use_window_params

```c
void Rast3d_use_window_params(void)
```

$GISBASE/include/grass/defs/raster3d.h:262  def: ~/dev/raster3d/windowio.c:263

## Rast3d_window_ptr

```c
RASTER3D_Region *Rast3d_window_ptr(void)
```

$GISBASE/include/grass/defs/raster3d.h:256  def: ~/dev/raster3d/window.c:62

## Rast3d_write_ascii

```c
void Rast3d_write_ascii(void *, const char *)
```

$GISBASE/include/grass/defs/raster3d.h:382  def: ~/dev/raster3d/writeascii.c:18

## Rast3d_write_cats

```c
int Rast3d_write_cats(const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster3d.h:66

## Rast3d_write_colors

```c
int Rast3d_write_colors(const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/raster3d.h:75

## Rast3d_write_doubles

```c
int Rast3d_write_doubles(int, int, const double *, int)
```

$GISBASE/include/grass/defs/raster3d.h:92  def: ~/dev/raster3d/doubleio.c:9

## Rast3d_write_header

```c
int Rast3d_write_header(RASTER3D_Map *, int, int, double, double, double, double, double, double, int, int, int, double, double, double, int, int, int, int, int, int, int, int, int, int, int, char *, int, int)
```

$GISBASE/include/grass/defs/raster3d.h:278  def: ~/dev/raster3d/header.c:235

## Rast3d_write_history

```c
int Rast3d_write_history(const char *, struct History *)
```

$GISBASE/include/grass/defs/raster3d.h:122

## Rast3d_write_ints

```c
int Rast3d_write_ints(int, int, const int *, int)
```

$GISBASE/include/grass/defs/raster3d.h:126  def: ~/dev/raster3d/intio.c:9

## Rast3d_write_tile

```c
int Rast3d_write_tile(RASTER3D_Map *, int, const void *, int)
```

$GISBASE/include/grass/defs/raster3d.h:371  def: ~/dev/raster3d/tilewrite.c:129

## Rast3d_write_tile_double

```c
int Rast3d_write_tile_double(RASTER3D_Map *, int, const void *)
```

$GISBASE/include/grass/defs/raster3d.h:373  def: ~/dev/raster3d/tilewrite.c:226

## Rast3d_write_tile_float

```c
int Rast3d_write_tile_float(RASTER3D_Map *, int, const void *)
```

$GISBASE/include/grass/defs/raster3d.h:372  def: ~/dev/raster3d/tilewrite.c:202

