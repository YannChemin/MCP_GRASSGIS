# grass.temporal.temporal_algebra

See the source under the GRASS Python prefix (`etc/python/grass/temporal/temporal_algebra/`).

class **FatalError**(msg) -> 'None'

Common base class for all non-exit exceptions.

Source: `/usr/local/grass86/etc/python/grass/temporal/temporal_algebra.py:754`


class **GlobalTemporalVar**() -> 'None'

This class handles global temporal variable conditional expressions,

Source: `/usr/local/grass86/etc/python/grass/temporal/temporal_algebra.py:703`

- **get_type**(self) -> "Literal['global', 'boolean', 'operator', 'timediff'] | None" - 
- **get_type_value**(self) - 

class **TemporalAlgebraLexer**(/, *args, **kwargs)

Lexical analyzer for the GRASS temporal algebra

Source: `/usr/local/grass86/etc/python/grass/temporal/temporal_algebra.py:479`

- **build**(self, **kwargs) -> 'None' - 
- **t_DATE**(self, t) - "\d\d\d\d-(0[1-9]|1[012])-(0[1-9]|[12][0-9]|3[01])"
- **t_DATETIME**(self, t) - "\d\d\d\d-(0[1-9]|1[012])-(0[1-9]|[12][0-9]|3[01])[ T](0[0-9]|1(0-9)|2[0-4]):(0[0-9]|[1-5][0-9]|60):(0[0-9]|[1-5][0-9]|60)"
- **t_FLOAT**(self, t) - -?\d+\.\d*(e-?\d+)?
- **t_INT**(self, t) - -?\d+
- **t_LIST**(self, t) - [\[][.]*[\]]
- **t_NAME**(self, t) - [a-zA-Z_][a-zA-Z_0-9\@]*
- **t_TIME**(self, t) - "(0[0-9]|1[0-9]|2[0-4]):(0[0-9]|[1-5][0-9]|60):(0[0-9]|[1-5][0-9]|60)"
- **t_error**(self, t) - 
- **t_newline**(self, t) -> 'None' - \n+
- **temporal_symbol**(self, t) - 
- **test**(self, data) -> 'None' - 

class **TemporalAlgebraParser**(pid: 'int | None' = None, run: 'bool' = True, debug: 'bool' = False, spatial: 'bool' = False, register_null: 'bool' = False, dry_run: 'bool' = False, nprocs: 'int' = 1, time_suffix=None) -> 'None'

The temporal algebra class

Source: `/usr/local/grass86/etc/python/grass/temporal/temporal_algebra.py:762`

- **_check_spatial_topology_entries**(self, spatial_topo_list, spatial_relations) - Check the spatial topology entries in the spatial relation list
- **_check_spatial_topology_relation**(self, spatial_topo_list, map_a, map_b) - Check if map_b has one of the spatial topological relations to map_a that is
- **_check_topology**(self, topolist) - Check the topology definitions of the expression
- **_remove_maps**(self, namelist, map_type) -> 'None' - Remove maps of specific type
- **assign_bool_value**(self, map_i, temporal_topo_list=['EQUAL'], spatial_topo_list=[]) -> 'bool' - Function to assign boolean map value based on the map_values from the
- **build_condition_list**(self, tvarexpr, thenlist, topolist=['EQUAL']) - This function evaluates temporal variable expressions of a conditional
- **build_spatio_temporal_topology_list**(self, maplistA, maplistB=None, topolist=['EQUAL'], assign_val: 'bool' = False, count_map: 'bool' = False, compare_bool: 'bool' = False, compop=None, aggregate=None) - Build spatio-temporal topology for two space time data sets, copy map objects
- **check_stds**(self, input, clear: 'bool' = False, stds_type=None, check_type: 'bool' = True) - Check if input space time dataset exist in database and return its map list.
- **compare_bool_value**(self, map_i, compop, aggregate, temporal_topo_list=['EQUAL'], spatial_topo_list=[]) - Function to evaluate two map lists with boolean values by boolean
- **compare_values**(self, left, comp, right) - Compare two values with the given comparison operator.
- **eval_condition_list**(self, maplist, inverse: 'bool' = False) - This function evaluates conditional values of a map list.
- **eval_datetime_str**(self, tfuncval, comp, value) - Compare two values with the given comparison operator.
- **eval_global_var**(self, gvar, maplist) - This function evaluates a global variable expression for a map list.
- **eval_map_list**(self, maplist, thenlist, topolist=['EQUAL']) - This function transfers boolean values from temporal expression
- **eval_toperator**(self, operator, optype='relation') - This function evaluates a string containing temporal operations.
- **generate_map_name**(self) - Generate an unique  map name and register it in the objects map list
- **generate_new_map**(self, base_map, bool_op='and', copy: 'bool' = True, rename: 'bool' = True, remove: 'bool' = False) - Generate a new map using the spatio-temporal extent of the base map
- **get_temporal_func_dict**(self, map) - This function creates a dictionary containing temporal functions for a
- **overlay_map_extent**(self, mapA, mapB, bool_op=None, temp_op='l', copy: 'bool' = False) - Compute the spatio-temporal extent of two topological related maps
- **p_compare_op**(self, t) -> 'None' - comp_op : CEQUALS
- **p_error**(self, t) - 
- **p_expr_condition_elif**(self, t) -> 'None' - expr : IF LPAREN t_var_expr COMMA stds COMMA stds RPAREN
- **p_expr_condition_elif_relation**(self, t) -> 'None' - expr : IF LPAREN T_REL_OPERATOR COMMA t_var_expr COMMA stds COMMA stds RPAREN
- **p_expr_condition_if**(self, t) -> 'None' - expr : IF LPAREN t_var_expr COMMA stds RPAREN
- **p_expr_condition_if_relation**(self, t) -> 'None' - expr : IF LPAREN T_REL_OPERATOR COMMA t_var_expr COMMA stds RPAREN
- **p_expr_str3ds_function**(self, t) -> 'None' - expr : STR3DS LPAREN stds RPAREN
- **p_expr_strds_function**(self, t) -> 'None' - expr : STRDS LPAREN stds RPAREN
- **p_expr_stvds_function**(self, t) -> 'None' - expr : STVDS LPAREN stds RPAREN
- **p_expr_t_buff**(self, t) -> 'None' - expr : BUFF_T LPAREN stds COMMA QUOTE  number NAME QUOTE RPAREN
- **p_expr_t_not_select**(self, t) -> 'None' - expr : stds T_NOT_SELECT stds
- **p_expr_t_select**(self, t) -> 'None' - expr : stds T_SELECT stds
- **p_expr_t_select_operator**(self, t) -> 'None' - expr : stds T_SELECT_OPERATOR stds
- **p_expr_t_shift**(self, t) -> 'None' - expr : TSHIFT LPAREN stds COMMA QUOTE  number NAME QUOTE RPAREN
- **p_expr_t_snap**(self, t) -> 'None' - expr : TSNAP LPAREN stds RPAREN
- **p_expr_time_const**(self, t) -> 'None' - expr : t_var LPAREN NAME COMMA INT RPAREN
- **p_expr_tmap_function**(self, t) - expr : TMAP LPAREN stds RPAREN
- **p_expr_tmerge_function**(self, t) - expr : MERGE LPAREN stds COMMA stds RPAREN
- **p_number**(self, t) -> 'None' - number : INT
- **p_paren_expr**(self, t) -> 'None' - expr : LPAREN expr RPAREN
- **p_statement_assign**(self, t) -> 'None' - statement : stds EQUALS expr
- **p_stds_1**(self, t) -> 'None' - stds : NAME
- **p_t_hash**(self, t) -> 'None' - t_hash_var : stds HASH stds
- **p_t_hash2**(self, t) -> 'None' - t_hash_var : stds T_HASH_OPERATOR stds
- **p_t_hash_paren**(self, t) -> 'None' - t_hash_var : LPAREN t_hash_var RPAREN
- **p_t_td_var**(self, t) -> 'None' - t_td_var : TD LPAREN stds RPAREN
- **p_t_time_var**(self, t) -> 'None' - t_var : START_DOY
- **p_t_var_expr_comp**(self, t) -> 'None' - t_var_expr : t_var_expr AND AND t_var_expr
- **p_t_var_expr_comp_op**(self, t) -> 'None' - t_var_expr : t_var_expr T_COMP_OPERATOR t_var_expr
- **p_t_var_expr_number**(self, t) -> 'None' - t_var_expr : t_var LPAREN stds RPAREN comp_op number
- **p_t_var_expr_td_hash**(self, t) -> 'None' - t_var_expr : t_td_var   comp_op number
- **p_t_var_expr_time**(self, t) -> 'None' - t_var_expr : START_TIME     LPAREN stds RPAREN comp_op TIME
- **parse**(self, expression, stdstype='strds', maptype='rast', mapclass=<class 'grass.temporal.space_time_datasets.RasterDataset'>, basename=None, overwrite: 'bool' = False) - Parse the algebra expression and run the computation
- **perform_temporal_selection**(self, maplistA, maplistB, topolist=['EQUAL'], inverse: 'bool' = False, assign_val: 'bool' = False) - This function performs temporal selection operation.
- **remove_maps**(self) -> 'None' - Removes empty or intermediate maps of different type.
- **set_granularity**(self, maplistA, maplistB, toperator='l', topolist=['EQUAL']) - This function sets the temporal extends of a list of maps based on
- **set_temporal_extent_list**(self, maplist, topolist=['EQUAL'], temporal='l') - Change temporal extent of map list based on temporal relations to
- **setup_common_granularity**(self, expression, stdstype='strds', lexer=None) -> 'bool' - Configure the temporal algebra to use the common granularity of all

