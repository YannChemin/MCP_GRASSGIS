# grass.temporal.datetime_math

See the source under the GRASS Python prefix (`etc/python/grass/temporal/datetime_math/`).

- **DAY_IN_SECONDS** = `86400` 

- **SECOND_AS_DAY** = `1.1574074074074073e-05` 

## adjust_datetime_to_granularity(mydate: 'datetime', granularity)

Modify the datetime object to fit the given granularity

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:353`

## check_datetime_string(time_string: 'str', use_dateutil: 'bool' = True)

Check if  a string can be converted into a datetime object and return the object

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:714`

## compute_datetime_delta(start: 'datetime', end: 'datetime') -> 'datetime_delta'

Return a dictionary with the accumulated delta in year, month, day,

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:506`

## create_numeric_suffix(base, count: 'int', zeros: 'str') -> 'str'

Create a string based on count and number of zeros decided by zeros

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:984`

## create_suffix_from_datetime(start_time: 'datetime', granularity: 'str') -> 'str'

Create a datetime string based on a datetime object and a provided

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:924`

## create_time_suffix(mapp, end: 'bool' = False) -> 'str'

Create a datetime string based on a map datetime object

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:969`

class **datetime_delta**(/, *args, **kwargs)

Typed dictionary to return the accumulated delta in year, month, day,

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:493`


## datetime_to_grass_datetime_string(dt: 'datetime | None') -> 'str'

Convert a python datetime object into a GRASS datetime string

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:852`

## decrement_datetime_by_string(mydate: 'datetime', increment: 'str', mult=1) -> 'datetime | None'

Return a new datetime object decremented with the provided

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:59`

- **has_dateutil** = `True` 

## increment_datetime_by_string(mydate: 'datetime', increment: 'str', mult=1) -> 'datetime | None'

Return a new datetime object incremented with the provided

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:126`

## modify_datetime(mydate: 'datetime', years=0, months=0, weeks=0, days=0, hours=0, minutes=0, seconds=0) -> 'datetime'

Return a new datetime object incremented with the provided

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:273`

## modify_datetime_by_string(mydate: 'datetime', increment: 'str', mult=1, sign: 'int' = 1) -> 'datetime | None'

Return a new datetime object incremented with the provided

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:200`

## relative_time_to_time_delta(value: 'float') -> 'timedelta'

Convert the double value representing days into a timedelta object.

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:30`

## relative_time_to_time_delta_seconds(value: 'float') -> 'timedelta'

Convert the double value representing seconds into a timedelta object.

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:43`

## string_to_datetime(time_string: 'str') -> 'datetime | None'

Convert a string into a datetime object

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:819`

## time_delta_to_relative_time(delta: 'timedelta') -> 'float'

Convert the time delta into a double value, representing days.

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:38`

## time_delta_to_relative_time_seconds(delta: 'timedelta') -> 'float'

Convert the time delta into a double value, representing seconds.

Source: `/usr/local/grass86/etc/python/grass/temporal/datetime_math.py:50`

