# lib/rowio - `defs/rowio.h`

7 documented prototypes. Header: `$GISBASE/include/grass/defs/rowio.h`.

## Rowio_fileno

```c
int Rowio_fileno(const ROWIO *)
```

$GISBASE/include/grass/defs/rowio.h:4  def: ~/dev/rowio/fileno.c:23

## Rowio_flush

```c
void Rowio_flush(ROWIO *)
```

$GISBASE/include/grass/defs/rowio.h:7  def: ~/dev/rowio/get.c:86

## Rowio_forget

```c
void Rowio_forget(ROWIO *, int)
```

$GISBASE/include/grass/defs/rowio.h:5  def: ~/dev/rowio/forget.c:20

## Rowio_get

```c
void *Rowio_get(ROWIO *, int)
```

$GISBASE/include/grass/defs/rowio.h:6  def: ~/dev/rowio/get.c:38

## Rowio_put

```c
int Rowio_put(ROWIO *, const void *, int)
```

$GISBASE/include/grass/defs/rowio.h:8  def: ~/dev/rowio/put.c:38

## Rowio_release

```c
void Rowio_release(ROWIO *)
```

$GISBASE/include/grass/defs/rowio.h:9  def: ~/dev/rowio/release.c:5

## Rowio_setup

```c
int Rowio_setup(ROWIO *, int, int, int, int (*)(int, void *, int, int), int (*)(int, const void *, int, int))
```

$GISBASE/include/grass/defs/rowio.h:10  def: ~/dev/rowio/setup.c:41

