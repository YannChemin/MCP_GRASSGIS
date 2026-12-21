# sqlp - `defs/sqlp.h`

28 documented prototypes. Header: `$GISBASE/include/grass/defs/sqlp.h`.

## my_yyinput

```c
int my_yyinput(char *buf, int max_size)
```

$GISBASE/include/grass/defs/sqlp.h:4  def: ~/dev/db/sqlp/sqlp.yy.c:2257

## sqpAllocCol

```c
int sqpAllocCol(SQLPSTMT *st, int n)
```

$GISBASE/include/grass/defs/sqlp.h:16  def: ~/dev/db/sqlp/alloc.c:33

## sqpAllocCom

```c
int sqpAllocCom(SQLPSTMT *st, int n)
```

$GISBASE/include/grass/defs/sqlp.h:18

## sqpAllocVal

```c
int sqpAllocVal(SQLPSTMT *st, int n)
```

$GISBASE/include/grass/defs/sqlp.h:17  def: ~/dev/db/sqlp/alloc.c:54

## sqpAssignment

```c
void sqpAssignment(char *column, char *strval, int intval, double dblval, SQLPNODE *expr, int type)
```

$GISBASE/include/grass/defs/sqlp.h:26  def: ~/dev/db/sqlp/sql.c:158

## sqpColumn

```c
void sqpColumn(char *column)
```

$GISBASE/include/grass/defs/sqlp.h:23  def: ~/dev/db/sqlp/sql.c:98

## sqpColumnDef

```c
void sqpColumnDef(char *column, int type, int width, int decimals)
```

$GISBASE/include/grass/defs/sqlp.h:24  def: ~/dev/db/sqlp/sql.c:110

## sqpCommand

```c
void sqpCommand(int command)
```

$GISBASE/include/grass/defs/sqlp.h:21  def: ~/dev/db/sqlp/sql.c:86

## sqpCopyValue

```c
void sqpCopyValue(SQLPVALUE *from, SQLPVALUE *to)
```

$GISBASE/include/grass/defs/sqlp.h:11  def: ~/dev/db/sqlp/sql.c:57

## sqpFreeNode

```c
void sqpFreeNode(SQLPNODE *)
```

$GISBASE/include/grass/defs/sqlp.h:38  def: ~/dev/db/sqlp/sql.c:256

## sqpFreeStmt

```c
int sqpFreeStmt(SQLPSTMT *st)
```

$GISBASE/include/grass/defs/sqlp.h:14  def: ~/dev/db/sqlp/alloc.c:72

## sqpInitParser

```c
int sqpInitParser(SQLPSTMT *st)
```

$GISBASE/include/grass/defs/sqlp.h:19  def: ~/dev/db/sqlp/sql.c:71

## sqpInitStmt

```c
SQLPSTMT *sqpInitStmt(void)
```

$GISBASE/include/grass/defs/sqlp.h:13  def: ~/dev/db/sqlp/alloc.c:23

## sqpInitValue

```c
void sqpInitValue(SQLPVALUE *val)
```

$GISBASE/include/grass/defs/sqlp.h:10  def: ~/dev/db/sqlp/sql.c:49

## sqpNewColumnNode

```c
SQLPNODE *sqpNewColumnNode(char *name)
```

$GISBASE/include/grass/defs/sqlp.h:35  def: ~/dev/db/sqlp/sql.c:227

## sqpNewExpressionNode

```c
SQLPNODE *sqpNewExpressionNode(int oper, SQLPNODE *left, SQLPNODE *right)
```

$GISBASE/include/grass/defs/sqlp.h:34  def: ~/dev/db/sqlp/sql.c:213

## sqpNewNode

```c
SQLPNODE *sqpNewNode(void)
```

$GISBASE/include/grass/defs/sqlp.h:32  def: ~/dev/db/sqlp/sql.c:205

## sqpNewValueNode

```c
SQLPNODE *sqpNewValueNode(char *strval, int intval, double dblval, int type)
```

$GISBASE/include/grass/defs/sqlp.h:36  def: ~/dev/db/sqlp/sql.c:239

## sqpOperatorCode

```c
int sqpOperatorCode(char *)
```

$GISBASE/include/grass/defs/sqlp.h:29  def: ~/dev/db/sqlp/sql.c:276

## sqpOperatorName

```c
char *sqpOperatorName(int)
```

$GISBASE/include/grass/defs/sqlp.h:30  def: ~/dev/db/sqlp/sql.c:322

## sqpOrderColumn

```c
void sqpOrderColumn(char *col, int dir)
```

$GISBASE/include/grass/defs/sqlp.h:28  def: ~/dev/db/sqlp/sql.c:196

## sqpPrintStmt

```c
int sqpPrintStmt(SQLPSTMT *st)
```

$GISBASE/include/grass/defs/sqlp.h:15  def: ~/dev/db/sqlp/print.c:59

## sqpSaveStr

```c
int sqpSaveStr(SQLPVALUE *st, char *c)
```

$GISBASE/include/grass/defs/sqlp.h:9  def: ~/dev/db/sqlp/sql.c:37

## sqpTable

```c
void sqpTable(char *table)
```

$GISBASE/include/grass/defs/sqlp.h:22  def: ~/dev/db/sqlp/sql.c:92

## sqpValue

```c
void sqpValue(char *strval, int intval, double dblval, int type)
```

$GISBASE/include/grass/defs/sqlp.h:25  def: ~/dev/db/sqlp/sql.c:125

## yyerror

```c
void yyerror(const char *s)
```

$GISBASE/include/grass/defs/sqlp.h:5  def: ~/dev/db/sqlp/sqlp.yy.c:2280

## yyparse

```c
int yyparse(void)
```

$GISBASE/include/grass/defs/sqlp.h:6

## yywrap

```c
int yywrap(void)
```

$GISBASE/include/grass/defs/sqlp.h:7  def: ~/dev/db/sqlp/sqlp.yy.c:2297

