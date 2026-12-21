# ccmath_grass - `ccmath_grass.h`

61 documented prototypes. Header: `$GISBASE/include/grass/ccmath_grass.h`.

## atou1

```c
void atou1(double *a, int m, int n)
```

$GISBASE/include/grass/ccmath_grass.h:137  def: ~/dev/external/ccmath/atou1.c:9

## atovm

```c
void atovm(double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:139  def: ~/dev/external/ccmath/atovm.c:8

## chouse

```c
void chouse(Cpx *a, double *d, double *ud, int n)
```

$GISBASE/include/grass/ccmath_grass.h:183  def: ~/dev/external/ccmath/chouse.c:12

## chousv

```c
void chousv(Cpx *a, double *d, double *ud, int n)
```

$GISBASE/include/grass/ccmath_grass.h:185  def: ~/dev/external/ccmath/chousv.c:12

## cmattr

```c
void cmattr(Cpx *a, Cpx *b, int m, int n)
```

$GISBASE/include/grass/ccmath_grass.h:167  def: ~/dev/external/ccmath/cmattr.c:11

## cmcpy

```c
void cmcpy(Cpx *a, Cpx *b, int n)
```

$GISBASE/include/grass/ccmath_grass.h:173  def: ~/dev/external/ccmath/cmcpy.c:11

## cminv

```c
int cminv(Cpx *a, int n)
```

$GISBASE/include/grass/ccmath_grass.h:143  def: ~/dev/external/ccmath/cminv.c:12

## cmmul

```c
void cmmul(Cpx *c, Cpx *a, Cpx *b, int n)
```

$GISBASE/include/grass/ccmath_grass.h:153  def: ~/dev/external/ccmath/cmmul.c:11

## cmmult

```c
void cmmult(Cpx *c, Cpx *a, Cpx *b, int m, int k, int n)
```

$GISBASE/include/grass/ccmath_grass.h:155  def: ~/dev/external/ccmath/cmmult.c:12

## cmprt

```c
void cmprt(Cpx *a, int n, int m, char *fmt)
```

$GISBASE/include/grass/ccmath_grass.h:161  def: ~/dev/external/ccmath/cmprt.c:11

## csolv

```c
int csolv(Cpx *a, Cpx *b, int n)
```

$GISBASE/include/grass/ccmath_grass.h:145  def: ~/dev/external/ccmath/csolv.c:12

## cvmul

```c
void cvmul(Cpx *vp, Cpx *mat, Cpx *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:157  def: ~/dev/external/ccmath/cvmul.c:11

## cvnrm

```c
Cpx cvnrm(Cpx *u, Cpx *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:159  def: ~/dev/external/ccmath/cvmul.c:26

## eigen

```c
void eigen(double *a, double *eval, int n)
```

$GISBASE/include/grass/ccmath_grass.h:71  def: ~/dev/external/ccmath/eigen.c:10

## eigval

```c
void eigval(double *a, double *eval, int n)
```

$GISBASE/include/grass/ccmath_grass.h:73  def: ~/dev/external/ccmath/eigval.c:10

## evmax

```c
double evmax(double *a, double *u, int n)
```

$GISBASE/include/grass/ccmath_grass.h:75  def: ~/dev/external/ccmath/evmax.c:10

## fmatprt

```c
void fmatprt(FILE *fp, double *a, int n, int m, char *fmt)
```

$GISBASE/include/grass/ccmath_grass.h:99  def: ~/dev/external/ccmath/matprt.c:24

## hconj

```c
void hconj(Cpx *u, int n)
```

$GISBASE/include/grass/ccmath_grass.h:165  def: ~/dev/external/ccmath/hconj.c:11

## heigval

```c
void heigval(Cpx *a, double *eval, int n)
```

$GISBASE/include/grass/ccmath_grass.h:149  def: ~/dev/external/ccmath/heigval.c:12

## heigvec

```c
void heigvec(Cpx *a, double *eval, int n)
```

$GISBASE/include/grass/ccmath_grass.h:147  def: ~/dev/external/ccmath/heigvec.c:12

## hevmax

```c
double hevmax(Cpx *a, Cpx *u, int n)
```

$GISBASE/include/grass/ccmath_grass.h:151  def: ~/dev/external/ccmath/hevmax.c:12

## hmgen

```c
void hmgen(Cpx *h, double *eval, Cpx *u, int n)
```

$GISBASE/include/grass/ccmath_grass.h:177  def: ~/dev/external/ccmath/hmgen.c:12

## house

```c
void house(double *a, double *d, double *ud, int n)
```

$GISBASE/include/grass/ccmath_grass.h:117  def: ~/dev/external/ccmath/house.c:10

## housev

```c
void housev(double *a, double *d, double *ud, int n)
```

$GISBASE/include/grass/ccmath_grass.h:119  def: ~/dev/external/ccmath/housev.c:10

## ldumat

```c
void ldumat(double *a, double *u, int m, int n)
```

$GISBASE/include/grass/ccmath_grass.h:133  def: ~/dev/external/ccmath/ldumat.c:9

## ldvmat

```c
void ldvmat(double *a, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:135  def: ~/dev/external/ccmath/ldvmat.c:8

## matprt

```c
void matprt(double *a, int n, int m, char *fmt)
```

$GISBASE/include/grass/ccmath_grass.h:97  def: ~/dev/external/ccmath/matprt.c:11

## mattr

```c
void mattr(double *a, double *b, int m, int n)
```

$GISBASE/include/grass/ccmath_grass.h:103  def: ~/dev/external/ccmath/mattr.c:8

## mcopy

```c
void mcopy(double *a, double *b, int m)
```

$GISBASE/include/grass/ccmath_grass.h:109  def: ~/dev/external/ccmath/mcopy.c:8

## minv

```c
int minv(double *a, int n)
```

$GISBASE/include/grass/ccmath_grass.h:57  def: ~/dev/external/ccmath/minv.c:10

## mmul

```c
void mmul(double *mat, double *a, double *b, int n)
```

$GISBASE/include/grass/ccmath_grass.h:89  def: ~/dev/external/ccmath/mmul.c:9

## ortho

```c
void ortho(double *evc, int n)
```

$GISBASE/include/grass/ccmath_grass.h:111  def: ~/dev/external/ccmath/ortho.c:11

## otrma

```c
void otrma(double *at, double *u, double *a, int n)
```

$GISBASE/include/grass/ccmath_grass.h:105  def: ~/dev/external/ccmath/otrma.c:9

## otrsm

```c
void otrsm(double *st, double *u, double *s0, int n)
```

$GISBASE/include/grass/ccmath_grass.h:107  def: ~/dev/external/ccmath/otrsm.c:9

## psinv

```c
int psinv(double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:59  def: ~/dev/external/ccmath/psinv.c:9

## qrbdi

```c
int qrbdi(double *d, double *e, int n)
```

$GISBASE/include/grass/ccmath_grass.h:127  def: ~/dev/external/ccmath/qrbdi.c:9

## qrbdu1

```c
int qrbdu1(double *d, double *e, double *u, int m, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:131  def: ~/dev/external/ccmath/qrbdu1.c:9

## qrbdv

```c
int qrbdv(double *d, double *e, double *u, int m, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:129  def: ~/dev/external/ccmath/qrbdv.c:9

## qrecvc

```c
void qrecvc(double *eval, Cpx *evec, double *ud, int n)
```

$GISBASE/include/grass/ccmath_grass.h:187  def: ~/dev/external/ccmath/qrecvc.c:11

## qreval

```c
int qreval(double *eval, double *ud, int n)
```

$GISBASE/include/grass/ccmath_grass.h:121  def: ~/dev/external/ccmath/qreval.c:9

## qrevec

```c
int qrevec(double *eval, double *evec, double *dp, int n)
```

$GISBASE/include/grass/ccmath_grass.h:123  def: ~/dev/external/ccmath/qrevec.c:9

## rmmult

```c
void rmmult(double *mat, double *a, double *b, int m, int k, int n)
```

$GISBASE/include/grass/ccmath_grass.h:91  def: ~/dev/external/ccmath/rmmult.c:9

## ruinv

```c
int ruinv(double *a, int n)
```

$GISBASE/include/grass/ccmath_grass.h:61  def: ~/dev/external/ccmath/ruinv.c:8

## smgen

```c
void smgen(double *a, double *eval, double *evec, int n)
```

$GISBASE/include/grass/ccmath_grass.h:113  def: ~/dev/external/ccmath/smgen.c:8

## solv

```c
int solv(double *a, double *b, int n)
```

$GISBASE/include/grass/ccmath_grass.h:63  def: ~/dev/external/ccmath/solv.c:10

## solvps

```c
int solvps(double *s, double *x, int n)
```

$GISBASE/include/grass/ccmath_grass.h:65  def: ~/dev/external/ccmath/solvps.c:9

## solvru

```c
int solvru(double *a, double *b, int n)
```

$GISBASE/include/grass/ccmath_grass.h:67  def: ~/dev/external/ccmath/solvru.c:8

## solvtd

```c
void solvtd(double *a, double *b, double *c, double *x, int m)
```

$GISBASE/include/grass/ccmath_grass.h:69  def: ~/dev/external/ccmath/solvtd.c:8

## sv2u1v

```c
int sv2u1v(double *d, double *a, int m, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:87  def: ~/dev/external/ccmath/sv2u1v.c:10

## sv2uv

```c
int sv2uv(double *d, double *a, double *u, int m, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:83  def: ~/dev/external/ccmath/sv2uv.c:10

## sv2val

```c
int sv2val(double *d, double *a, int m, int n)
```

$GISBASE/include/grass/ccmath_grass.h:79  def: ~/dev/external/ccmath/sv2val.c:10

## svdu1v

```c
int svdu1v(double *d, double *a, int m, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:85  def: ~/dev/external/ccmath/svdu1v.c:10

## svduv

```c
int svduv(double *d, double *a, double *u, int m, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:81  def: ~/dev/external/ccmath/svduv.c:10

## svdval

```c
int svdval(double *d, double *a, int m, int n)
```

$GISBASE/include/grass/ccmath_grass.h:77  def: ~/dev/external/ccmath/svdval.c:10

## trncm

```c
void trncm(Cpx *a, int n)
```

$GISBASE/include/grass/ccmath_grass.h:163  def: ~/dev/external/ccmath/trncm.c:11

## trnm

```c
void trnm(double *a, int n)
```

$GISBASE/include/grass/ccmath_grass.h:101  def: ~/dev/external/ccmath/trnm.c:8

## unitary

```c
void unitary(Cpx *u, int n)
```

$GISBASE/include/grass/ccmath_grass.h:175  def: ~/dev/external/ccmath/unitary.c:18

## utrncm

```c
void utrncm(Cpx *at, Cpx *u, Cpx *a, int n)
```

$GISBASE/include/grass/ccmath_grass.h:169  def: ~/dev/external/ccmath/utrncm.c:12

## utrnhm

```c
void utrnhm(Cpx *ht, Cpx *u, Cpx *h0, int n)
```

$GISBASE/include/grass/ccmath_grass.h:171  def: ~/dev/external/ccmath/utrnhm.c:12

## vmul

```c
void vmul(double *vp, double *mat, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:93  def: ~/dev/external/ccmath/vmul.c:8

## vnrm

```c
double vnrm(double *u, double *v, int n)
```

$GISBASE/include/grass/ccmath_grass.h:95  def: ~/dev/external/ccmath/vmul.c:21

