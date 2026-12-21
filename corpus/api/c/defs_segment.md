# lib/segment - `defs/segment.h`

11 documented prototypes. Header: `$GISBASE/include/grass/defs/segment.h`.

## Segment_close

```c
int Segment_close(SEGMENT *)
```

$GISBASE/include/grass/defs/segment.h:5  def: ~/dev/segment/close.c:32

## Segment_flush

```c
int Segment_flush(SEGMENT *)
```

$GISBASE/include/grass/defs/segment.h:6  def: ~/dev/segment/flush.c:29

## Segment_format

```c
int Segment_format(int, off_t, off_t, int, int, int)
```

$GISBASE/include/grass/defs/segment.h:7  def: ~/dev/segment/format.c:60

## Segment_format_nofill

```c
int Segment_format_nofill(int, off_t, off_t, int, int, int)
```

$GISBASE/include/grass/defs/segment.h:8  def: ~/dev/segment/format.c:97

## Segment_get

```c
int Segment_get(SEGMENT *, void *, off_t, off_t)
```

$GISBASE/include/grass/defs/segment.h:9  def: ~/dev/segment/get.c:36

## Segment_get_row

```c
int Segment_get_row(const SEGMENT *, void *, off_t)
```

$GISBASE/include/grass/defs/segment.h:10  def: ~/dev/segment/get_row.c:43

## Segment_init

```c
int Segment_init(SEGMENT *, int, int)
```

$GISBASE/include/grass/defs/segment.h:11  def: ~/dev/segment/init.c:52

## Segment_open

```c
int Segment_open(SEGMENT *, char *, off_t, off_t, int, int, int, int)
```

$GISBASE/include/grass/defs/segment.h:4  def: ~/dev/segment/open.c:44

## Segment_put

```c
int Segment_put(SEGMENT *, const void *, off_t, off_t)
```

$GISBASE/include/grass/defs/segment.h:12  def: ~/dev/segment/put.c:42

## Segment_put_row

```c
int Segment_put_row(const SEGMENT *, const void *, off_t)
```

$GISBASE/include/grass/defs/segment.h:13  def: ~/dev/segment/put_row.c:43

## Segment_release

```c
int Segment_release(SEGMENT *)
```

$GISBASE/include/grass/defs/segment.h:14  def: ~/dev/segment/release.c:33

