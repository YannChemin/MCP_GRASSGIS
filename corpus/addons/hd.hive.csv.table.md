# hd.hive.csv.table

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/hadoop/hd`
> **Language**: make, python. Entry point: `hd.hive.csv.table/hd.hive.csv.table.py`.
> **Status**: local source; not necessarily published online.

Hive table creator

## Interface (from parser directives / C definitions)

Flags:

- `-o` Optional if csvpath for loading data is delcared. overwrite all data in table.
- `-d` Firstly drop table if exists
- `-e` the EXTERNAL keyword lets you create a table and provide a LOCATION so that Hive does not use a default location for this table. This comes in handy if you already have data generated. When dropping an EXTERNAL table, data in the table is NOT deleted from the file system.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | yes |  | hiveserver2 | Type of database driver |
| table | string | yes |  |  | name of table |
| columns | string | yes |  |  | python dictionary {attribute:datatype} |
| stored | string | no |  | textfile | output |
| outputformat | string | no |  |  | output |
| csvpath | string | no |  |  | hdfs path specifying input data |
| partition | string | no |  |  | arget partition as a dict of partition columns and values |
| serde | string |  |  |  | java class for serialization of json |
| delimeter | string | yes |  | , | csv delimeter of fields |

## Source map

- `hd.db.connect/hd.db.connect.py`: `main@124`
- `hd.esri2vector/hd.esri2vector.py`: `main@46`
- `hd.hdfs.in.fs/hd.hdfs.in.fs.py`: `main@49`
- `hd.hdfs.in.vector/hd.hdfs.in.vector.py`: `main@55`
- `hd.hdfs.info/hd.hdfs.info.py`: `main@48`
- `hd.hdfs.out.vector/hd.hdfs.out.vector.py`: `main@71`
- `hd.hive.csv.table/hd.hive.csv.table.py`: `main@108`
- `hd.hive.execute/hd.hive.execute.py`: `main@47`
- `hd.hive.info/hd.hive.info.py`: `main@61`
- `hd.hive.json.table/hd.hive.json.table.py`: `main@91`
- `hd.hive.load/hd.hive.load.py`: `main@55`
- `hd.hive.select/hd.hive.select.py`: `main@55`
- `hdfsgrass/hdfs_grass_util.py`: `save_dict@6`, `read_dict@16`, `get_tmp_folder@35`
- `hdfswrapper/security_utils.py`: `get_kerberos_principal@26`, `get_components@38`, `replace_hostname_pattern@48`, `get_localhost_name@55`, `get_fqdn@59`
- `hdfswrapper/settings.py`: `configure_logging@44`
- `hdfswrapper/utils.py`: `TemporaryDirectory@12`, `generate_fernet_key@25`, `string2dict@33`, `find_ST_fnc@43`

