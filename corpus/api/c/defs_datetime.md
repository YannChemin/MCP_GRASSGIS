# lib/datetime - `defs/datetime.h`

63 documented prototypes. Header: `$GISBASE/include/grass/defs/datetime.h`.

## datetime_change_from_to

```c
int datetime_change_from_to(DateTime *dt, int from, int to, int round)
```

$GISBASE/include/grass/defs/datetime.h:8  def: ~/dev/datetime/change.c:53

## datetime_change_timezone

```c
int datetime_change_timezone(DateTime *dt, int minutes)
```

$GISBASE/include/grass/defs/datetime.h:78  def: ~/dev/datetime/tz2.c:20

## datetime_change_to_utc

```c
int datetime_change_to_utc(DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:79  def: ~/dev/datetime/tz2.c:57

## datetime_check_day

```c
int datetime_check_day(const DateTime *dt, int day)
```

$GISBASE/include/grass/defs/datetime.h:85  def: ~/dev/datetime/values.c:84

## datetime_check_fracsec

```c
int datetime_check_fracsec(const DateTime *dt, int fracsec)
```

$GISBASE/include/grass/defs/datetime.h:89  def: ~/dev/datetime/values.c:192

## datetime_check_hour

```c
int datetime_check_hour(const DateTime *dt, int hour)
```

$GISBASE/include/grass/defs/datetime.h:86  def: ~/dev/datetime/values.c:120

## datetime_check_increment

```c
int datetime_check_increment(const DateTime *src, const DateTime *incr)
```

$GISBASE/include/grass/defs/datetime.h:30  def: ~/dev/datetime/incr2.c:56

## datetime_check_minute

```c
int datetime_check_minute(const DateTime *dt, int minute)
```

$GISBASE/include/grass/defs/datetime.h:87  def: ~/dev/datetime/values.c:144

## datetime_check_month

```c
int datetime_check_month(const DateTime *dt, int month)
```

$GISBASE/include/grass/defs/datetime.h:84  def: ~/dev/datetime/values.c:50

## datetime_check_second

```c
int datetime_check_second(const DateTime *dt, double second)
```

$GISBASE/include/grass/defs/datetime.h:88  def: ~/dev/datetime/values.c:168

## datetime_check_timezone

```c
int datetime_check_timezone(const DateTime *dt, int minutes)
```

$GISBASE/include/grass/defs/datetime.h:71  def: ~/dev/datetime/tz1.c:23

## datetime_check_type

```c
int datetime_check_type(const DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:64  def: ~/dev/datetime/type.c:110

## datetime_check_year

```c
int datetime_check_year(const DateTime *dt, int year)
```

$GISBASE/include/grass/defs/datetime.h:83  def: ~/dev/datetime/values.c:26

## datetime_clear_error

```c
void datetime_clear_error(void)
```

$GISBASE/include/grass/defs/datetime.h:20  def: ~/dev/datetime/error.c:68

## datetime_copy

```c
void datetime_copy(DateTime *src, const DateTime *dst)
```

$GISBASE/include/grass/defs/datetime.h:11  def: ~/dev/datetime/copy.c:19

## datetime_days_in_month

```c
int datetime_days_in_month(int year, int month, int ad)
```

$GISBASE/include/grass/defs/datetime.h:42  def: ~/dev/datetime/misc.c:58

## datetime_days_in_year

```c
int datetime_days_in_year(int year, int ad)
```

$GISBASE/include/grass/defs/datetime.h:44  def: ~/dev/datetime/misc.c:37

## datetime_decompose_timezone

```c
void datetime_decompose_timezone(int tz, int *hours, int *minutes)
```

$GISBASE/include/grass/defs/datetime.h:80  def: ~/dev/datetime/tz2.c:79

## datetime_difference

```c
int datetime_difference(const DateTime *a, const DateTime *b, DateTime *result)
```

$GISBASE/include/grass/defs/datetime.h:14  def: ~/dev/datetime/diff.c:78

## datetime_error

```c
int datetime_error(int code, char *msg)
```

$GISBASE/include/grass/defs/datetime.h:17  def: ~/dev/datetime/error.c:27

## datetime_error_code

```c
int datetime_error_code(void)
```

$GISBASE/include/grass/defs/datetime.h:18  def: ~/dev/datetime/error.c:44

## datetime_error_msg

```c
char *datetime_error_msg(void)
```

$GISBASE/include/grass/defs/datetime.h:19  def: ~/dev/datetime/error.c:56

## datetime_format

```c
int datetime_format(const DateTime *dt, char *buf)
```

$GISBASE/include/grass/defs/datetime.h:23  def: ~/dev/datetime/format.c:25

## datetime_get_day

```c
int datetime_get_day(const DateTime *dt, int *day)
```

$GISBASE/include/grass/defs/datetime.h:94  def: ~/dev/datetime/values.c:300

## datetime_get_fracsec

```c
int datetime_get_fracsec(const DateTime *dt, int *fracsec)
```

$GISBASE/include/grass/defs/datetime.h:102  def: ~/dev/datetime/values.c:467

## datetime_get_hour

```c
int datetime_get_hour(const DateTime *dt, int *hour)
```

$GISBASE/include/grass/defs/datetime.h:96  def: ~/dev/datetime/values.c:347

## datetime_get_increment_type

```c
int datetime_get_increment_type(const DateTime *dt, int *mode, int *from, int *to, int *fracsec)
```

$GISBASE/include/grass/defs/datetime.h:33  def: ~/dev/datetime/incr3.c:40

## datetime_get_local_time

```c
void datetime_get_local_time(DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:39  def: ~/dev/datetime/local.c:80

## datetime_get_local_timezone

```c
int datetime_get_local_timezone(int *minutes)
```

$GISBASE/include/grass/defs/datetime.h:38  def: ~/dev/datetime/local.c:28

## datetime_get_minute

```c
int datetime_get_minute(const DateTime *dt, int *minute)
```

$GISBASE/include/grass/defs/datetime.h:98  def: ~/dev/datetime/values.c:387

## datetime_get_month

```c
int datetime_get_month(const DateTime *dt, int *month)
```

$GISBASE/include/grass/defs/datetime.h:92  def: ~/dev/datetime/values.c:255

## datetime_get_second

```c
int datetime_get_second(const DateTime *dt, double *second)
```

$GISBASE/include/grass/defs/datetime.h:100  def: ~/dev/datetime/values.c:427

## datetime_get_timezone

```c
int datetime_get_timezone(const DateTime *dt, int *minutes)
```

$GISBASE/include/grass/defs/datetime.h:72  def: ~/dev/datetime/tz1.c:44

## datetime_get_type

```c
int datetime_get_type(const DateTime *dt, int *mode, int *from, int *to, int *fracsec)
```

$GISBASE/include/grass/defs/datetime.h:61  def: ~/dev/datetime/type.c:56

## datetime_get_year

```c
int datetime_get_year(const DateTime *dt, int *year)
```

$GISBASE/include/grass/defs/datetime.h:90  def: ~/dev/datetime/values.c:210

## datetime_in_interval_day_second

```c
int datetime_in_interval_day_second(int x)
```

$GISBASE/include/grass/defs/datetime.h:66  def: ~/dev/datetime/type.c:150

## datetime_in_interval_year_month

```c
int datetime_in_interval_year_month(int x)
```

$GISBASE/include/grass/defs/datetime.h:65  def: ~/dev/datetime/type.c:145

## datetime_increment

```c
int datetime_increment(DateTime *src, DateTime *incr)
```

$GISBASE/include/grass/defs/datetime.h:26  def: ~/dev/datetime/incr1.c:67

## datetime_invert_sign

```c
void datetime_invert_sign(DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:57  def: ~/dev/datetime/sign.c:71

## datetime_is_absolute

```c
int datetime_is_absolute(const DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:67  def: ~/dev/datetime/type.c:165

## datetime_is_between

```c
int datetime_is_between(int x, int a, int b)
```

$GISBASE/include/grass/defs/datetime.h:5  def: ~/dev/datetime/between.c:7

## datetime_is_leap_year

```c
int datetime_is_leap_year(int year, int ad)
```

$GISBASE/include/grass/defs/datetime.h:43  def: ~/dev/datetime/misc.c:16

## datetime_is_negative

```c
int datetime_is_negative(const DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:54  def: ~/dev/datetime/sign.c:34

## datetime_is_positive

```c
int datetime_is_positive(const DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:53  def: ~/dev/datetime/sign.c:19

## datetime_is_relative

```c
int datetime_is_relative(const DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:68  def: ~/dev/datetime/type.c:180

## datetime_is_same

```c
int datetime_is_same(const DateTime *src, const DateTime *dst)
```

$GISBASE/include/grass/defs/datetime.h:47  def: ~/dev/datetime/same.c:21

## datetime_is_valid_increment

```c
int datetime_is_valid_increment(const DateTime *src, const DateTime *incr)
```

$GISBASE/include/grass/defs/datetime.h:29  def: ~/dev/datetime/incr2.c:19

## datetime_is_valid_timezone

```c
int datetime_is_valid_timezone(int minutes)
```

$GISBASE/include/grass/defs/datetime.h:75  def: ~/dev/datetime/tz1.c:101

## datetime_is_valid_type

```c
int datetime_is_valid_type(const DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:63  def: ~/dev/datetime/type.c:76

## datetime_scan

```c
int datetime_scan(DateTime *dt, const char *buf)
```

$GISBASE/include/grass/defs/datetime.h:50  def: ~/dev/datetime/scan.c:40

## datetime_set_day

```c
int datetime_set_day(DateTime *dt, int day)
```

$GISBASE/include/grass/defs/datetime.h:95  def: ~/dev/datetime/values.c:327

## datetime_set_fracsec

```c
int datetime_set_fracsec(DateTime *dt, int fracsec)
```

$GISBASE/include/grass/defs/datetime.h:103  def: ~/dev/datetime/values.c:487

## datetime_set_hour

```c
int datetime_set_hour(DateTime *dt, int hour)
```

$GISBASE/include/grass/defs/datetime.h:97  def: ~/dev/datetime/values.c:367

## datetime_set_increment_type

```c
int datetime_set_increment_type(const DateTime *src, DateTime *incr)
```

$GISBASE/include/grass/defs/datetime.h:35  def: ~/dev/datetime/incr3.c:82

## datetime_set_minute

```c
int datetime_set_minute(DateTime *dt, int minute)
```

$GISBASE/include/grass/defs/datetime.h:99  def: ~/dev/datetime/values.c:407

## datetime_set_month

```c
int datetime_set_month(DateTime *dt, int month)
```

$GISBASE/include/grass/defs/datetime.h:93  def: ~/dev/datetime/values.c:277

## datetime_set_negative

```c
void datetime_set_negative(DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:56  def: ~/dev/datetime/sign.c:60

## datetime_set_positive

```c
void datetime_set_positive(DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:55  def: ~/dev/datetime/sign.c:47

## datetime_set_second

```c
int datetime_set_second(DateTime *dt, double second)
```

$GISBASE/include/grass/defs/datetime.h:101  def: ~/dev/datetime/values.c:447

## datetime_set_timezone

```c
int datetime_set_timezone(DateTime *dt, int minutes)
```

$GISBASE/include/grass/defs/datetime.h:73  def: ~/dev/datetime/tz1.c:64

## datetime_set_type

```c
int datetime_set_type(DateTime *dt, int mode, int from, int to, int fracsec)
```

$GISBASE/include/grass/defs/datetime.h:60  def: ~/dev/datetime/type.c:36

## datetime_set_year

```c
int datetime_set_year(DateTime *dt, int year)
```

$GISBASE/include/grass/defs/datetime.h:91  def: ~/dev/datetime/values.c:232

## datetime_unset_timezone

```c
int datetime_unset_timezone(DateTime *dt)
```

$GISBASE/include/grass/defs/datetime.h:74  def: ~/dev/datetime/tz1.c:84

