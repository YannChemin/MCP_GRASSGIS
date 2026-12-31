# hd.db.connect

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/hadoop/hd`
> **Language**: make, python. Entry point: `hd.db.connect/hd.db.connect.py`.
> **Status**: local source; not necessarily published online.

Connection manager for Hive and Hadoop database

## Interface (from parser directives / C definitions)

Flags:

- `-c` Print table of connection
- `-p` Print active connection
- `-r` Remove all connections
- `-t` Test connection by conn_type
- `-a` Set active connection by conn_id and driver

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | no |  |  | Type of database driver |
| conn_id | string | no |  |  | Identificator of connection(free string) |
| host | string | no |  |  | host |
| port | integer | no |  |  | Port of db |
| login | string | no |  |  | Login |
| passwd | string | no |  |  | Password |
| schema | string | no |  |  | schema |
| authmechanism | string | no |  |  | Authentification mechanism type |
| connectionuri | string | no |  |  | connection uri string of database |
| rmid | integer | no |  |  | Remove connection by id |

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

