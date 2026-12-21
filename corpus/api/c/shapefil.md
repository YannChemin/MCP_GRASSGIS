# lib/external (shapelib) - `shapefil.h`

62 documented prototypes. Header: `$GISBASE/include/grass/shapefil.h`.

## DBFAddField

```c
int SHPAPI_CALL DBFAddField(DBFHandle hDBF, const char *pszFieldName, DBFFieldType eType, int nWidth, int nDecimals)
```

$GISBASE/include/grass/shapefil.h:489  def: ~/dev/external/shapelib/dbfopen.c:751

## DBFAddNativeFieldType

```c
int SHPAPI_CALL DBFAddNativeFieldType(DBFHandle hDBF, const char *pszFieldName, char chType, int nWidth, int nDecimals)
```

$GISBASE/include/grass/shapefil.h:492  def: ~/dev/external/shapelib/dbfopen.c:795

## DBFAlterFieldDefn

```c
int SHPAPI_CALL DBFAlterFieldDefn(DBFHandle psDBF, int iField, const char *pszFieldName, char chType, int nWidth, int nDecimals)
```

$GISBASE/include/grass/shapefil.h:499  def: ~/dev/external/shapelib/dbfopen.c:2109

## DBFCloneEmpty

```c
DBFHandle SHPAPI_CALL DBFCloneEmpty(const DBFHandle psDBF, const char *pszFilename)
```

$GISBASE/include/grass/shapefil.h:544  def: ~/dev/external/shapelib/dbfopen.c:1680

## DBFClose

```c
void SHPAPI_CALL DBFClose(DBFHandle hDBF)
```

$GISBASE/include/grass/shapefil.h:547  def: ~/dev/external/shapelib/dbfopen.c:568

## DBFCreate

```c
DBFHandle SHPAPI_CALL DBFCreate(const char *pszDBFFile)
```

$GISBASE/include/grass/shapefil.h:480  def: ~/dev/external/shapelib/dbfopen.c:616

## DBFCreateEx

```c
DBFHandle SHPAPI_CALL DBFCreateEx(const char *pszDBFFile, const char *pszCodePage)
```

$GISBASE/include/grass/shapefil.h:481  def: ~/dev/external/shapelib/dbfopen.c:627

## DBFCreateLL

```c
DBFHandle SHPAPI_CALL DBFCreateLL(const char *pszDBFFile, const char *pszCodePage, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:483  def: ~/dev/external/shapelib/dbfopen.c:643

## DBFDeleteField

```c
int SHPAPI_CALL DBFDeleteField(DBFHandle hDBF, int iField)
```

$GISBASE/include/grass/shapefil.h:495  def: ~/dev/external/shapelib/dbfopen.c:1847

## DBFGetFieldCount

```c
int SHPAPI_CALL DBFGetFieldCount(const DBFHandle psDBF)
```

$GISBASE/include/grass/shapefil.h:487  def: ~/dev/external/shapelib/dbfopen.c:1253

## DBFGetFieldIndex

```c
int SHPAPI_CALL DBFGetFieldIndex(const DBFHandle psDBF, const char *pszFieldName)
```

$GISBASE/include/grass/shapefil.h:507  def: ~/dev/external/shapelib/dbfopen.c:1756

## DBFGetFieldInfo

```c
DBFFieldType SHPAPI_CALL DBFGetFieldInfo(const DBFHandle psDBF, int iField, char *pszFieldName, int *pnWidth, int *pnDecimals)
```

$GISBASE/include/grass/shapefil.h:503  def: ~/dev/external/shapelib/dbfopen.c:1277

## DBFGetNativeFieldType

```c
char SHPAPI_CALL DBFGetNativeFieldType(const DBFHandle hDBF, int iField)
```

$GISBASE/include/grass/shapefil.h:549  def: ~/dev/external/shapelib/dbfopen.c:1740

## DBFGetRecordCount

```c
int SHPAPI_CALL DBFGetRecordCount(const DBFHandle psDBF)
```

$GISBASE/include/grass/shapefil.h:488  def: ~/dev/external/shapelib/dbfopen.c:1264

## DBFIsAttributeNULL

```c
int SHPAPI_CALL DBFIsAttributeNULL(const DBFHandle hDBF, int iShape, int iField)
```

$GISBASE/include/grass/shapefil.h:519  def: ~/dev/external/shapelib/dbfopen.c:1235

## DBFIsRecordDeleted

```c
int SHPAPI_CALL DBFIsRecordDeleted(const DBFHandle psDBF, int iShape)
```

$GISBASE/include/grass/shapefil.h:540  def: ~/dev/external/shapelib/dbfopen.c:1776

## DBFMarkRecordDeleted

```c
int SHPAPI_CALL DBFMarkRecordDeleted(DBFHandle psDBF, int iShape, int bIsDeleted)
```

$GISBASE/include/grass/shapefil.h:541  def: ~/dev/external/shapelib/dbfopen.c:1800

## DBFOpen

```c
DBFHandle SHPAPI_CALL DBFOpen(const char *pszDBFFile, const char *pszAccess)
```

$GISBASE/include/grass/shapefil.h:477  def: ~/dev/external/shapelib/dbfopen.c:300

## DBFOpenLL

```c
DBFHandle SHPAPI_CALL DBFOpenLL(const char *pszDBFFile, const char *pszAccess, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:478  def: ~/dev/external/shapelib/dbfopen.c:331

## DBFReadDateAttribute

```c
SHPDate SHPAPI_CALL DBFReadDateAttribute(DBFHandle hDBF, int iShape, int iField)
```

$GISBASE/include/grass/shapefil.h:517  def: ~/dev/external/shapelib/dbfopen.c:1146

## DBFReadDoubleAttribute

```c
double SHPAPI_CALL DBFReadDoubleAttribute(DBFHandle hDBF, int iShape, int iField)
```

$GISBASE/include/grass/shapefil.h:511  def: ~/dev/external/shapelib/dbfopen.c:1102

## DBFReadIntegerAttribute

```c
int SHPAPI_CALL DBFReadIntegerAttribute(DBFHandle hDBF, int iShape, int iField)
```

$GISBASE/include/grass/shapefil.h:510  def: ~/dev/external/shapelib/dbfopen.c:1084

## DBFReorderFields

```c
int SHPAPI_CALL DBFReorderFields(DBFHandle psDBF, const int *panMap)
```

$GISBASE/include/grass/shapefil.h:497  def: ~/dev/external/shapelib/dbfopen.c:1972

## DBFSetLastModifiedDate

```c
void SHPAPI_CALL DBFSetLastModifiedDate(DBFHandle psDBF, int nYYSince1900, int nMM, int nDD)
```

$GISBASE/include/grass/shapefil.h:553  def: ~/dev/external/shapelib/dbfopen.c:286

## DBFSetWriteEndOfFileChar

```c
void SHPAPI_CALL DBFSetWriteEndOfFileChar(DBFHandle psDBF, int bWriteFlag)
```

$GISBASE/include/grass/shapefil.h:556  def: ~/dev/external/shapelib/dbfopen.c:2357

## DBFUpdateHeader

```c
void SHPAPI_CALL DBFUpdateHeader(DBFHandle hDBF)
```

$GISBASE/include/grass/shapefil.h:548  def: ~/dev/external/shapelib/dbfopen.c:252

## DBFWriteAttributeDirectly

```c
int SHPAPI_CALL DBFWriteAttributeDirectly(DBFHandle psDBF, int hEntity, int iField, const void *pValue)
```

$GISBASE/include/grass/shapefil.h:534  def: ~/dev/external/shapelib/dbfopen.c:1451

## DBFWriteDateAttribute

```c
int SHPAPI_CALL DBFWriteDateAttribute(DBFHandle hDBF, int iShape, int iField, const SHPDate *dateFieldValue)
```

$GISBASE/include/grass/shapefil.h:532  def: ~/dev/external/shapelib/dbfopen.c:1587

## DBFWriteDoubleAttribute

```c
int SHPAPI_CALL DBFWriteDoubleAttribute(DBFHandle hDBF, int iShape, int iField, double dFieldValue)
```

$GISBASE/include/grass/shapefil.h:524  def: ~/dev/external/shapelib/dbfopen.c:1520

## DBFWriteIntegerAttribute

```c
int SHPAPI_CALL DBFWriteIntegerAttribute(DBFHandle hDBF, int iShape, int iField, int nFieldValue)
```

$GISBASE/include/grass/shapefil.h:522  def: ~/dev/external/shapelib/dbfopen.c:1533

## DBFWriteLogicalAttribute

```c
int SHPAPI_CALL DBFWriteLogicalAttribute(DBFHandle hDBF, int iShape, int iField, const char lFieldValue)
```

$GISBASE/include/grass/shapefil.h:530  def: ~/dev/external/shapelib/dbfopen.c:1573

## DBFWriteNULLAttribute

```c
int SHPAPI_CALL DBFWriteNULLAttribute(DBFHandle hDBF, int iShape, int iField)
```

$GISBASE/include/grass/shapefil.h:528  def: ~/dev/external/shapelib/dbfopen.c:1562

## DBFWriteStringAttribute

```c
int SHPAPI_CALL DBFWriteStringAttribute(DBFHandle hDBF, int iShape, int iField, const char *pszFieldValue)
```

$GISBASE/include/grass/shapefil.h:526  def: ~/dev/external/shapelib/dbfopen.c:1548

## DBFWriteTuple

```c
int SHPAPI_CALL DBFWriteTuple(DBFHandle psDBF, int hEntity, const void *pRawTuple)
```

$GISBASE/include/grass/shapefil.h:537  def: ~/dev/external/shapelib/dbfopen.c:1611

## SASetupDefaultHooks

```c
void SHPAPI_CALL SASetupDefaultHooks(SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:151  def: ~/dev/external/shapelib/safileio.c:91

## SASetupUtf8Hooks

```c
void SHPAPI_CALL SASetupUtf8Hooks(SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:153  def: ~/dev/external/shapelib/safileio.c:167

## SBNCloseDiskTree

```c
void SHPAPI_CALL SBNCloseDiskTree(SBNSearchHandle hSBN)
```

$GISBASE/include/grass/shapefil.h:396

## SBNOpenDiskTree

```c
SBNSearchHandle SHPAPI_CALL SBNOpenDiskTree(const char *pszSBNFilename, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:393

## SBNSearchFreeIds

```c
void SHPAPI_CALL SBNSearchFreeIds(int *panShapeId)
```

$GISBASE/include/grass/shapefil.h:406

## SHPAPI_CALL1

```c
SHPObject SHPAPI_CALL1(*) SHPReadObject(const SHPHandle hSHP, int iShape)
```

$GISBASE/include/grass/shapefil.h:293  def: ~/dev/external/shapelib/shpopen.c:1179, ~/dev/external/shapelib/shpopen.c:1308

## SHPCheckBoundsOverlap

```c
int SHPAPI_CALL SHPCheckBoundsOverlap(const double *, const double *, const double *, const double *, int)
```

$GISBASE/include/grass/shapefil.h:366

## SHPClose

```c
void SHPAPI_CALL SHPClose(SHPHandle hSHP)
```

$GISBASE/include/grass/shapefil.h:310  def: ~/dev/external/shapelib/shpopen.c:851

## SHPCloseDiskTree

```c
void SHPAPI_CALL SHPCloseDiskTree(SHPTreeDiskHandle hDiskTree)
```

$GISBASE/include/grass/shapefil.h:377

## SHPComputeExtents

```c
void SHPAPI_CALL SHPComputeExtents(SHPObject *psObject)
```

$GISBASE/include/grass/shapefil.h:298  def: ~/dev/external/shapelib/shpopen.c:1147

## SHPCreate

```c
SHPHandle SHPAPI_CALL SHPCreate(const char *pszShapeFile, int nShapeType)
```

$GISBASE/include/grass/shapefil.h:286  def: ~/dev/external/shapelib/shpopen.c:944

## SHPCreateLL

```c
SHPHandle SHPAPI_CALL SHPCreateLL(const char *pszShapeFile, int nShapeType, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:287  def: ~/dev/external/shapelib/shpopen.c:960

## SHPDestroyObject

```c
void SHPAPI_CALL SHPDestroyObject(SHPObject *psObject)
```

$GISBASE/include/grass/shapefil.h:297  def: ~/dev/external/shapelib/shpopen.c:2725

## SHPDestroyTree

```c
void SHPAPI_CALL SHPDestroyTree(SHPTree *hTree)
```

$GISBASE/include/grass/shapefil.h:355

## SHPGetInfo

```c
void SHPAPI_CALL SHPGetInfo(const SHPHandle hSHP, int *pnEntities, int *pnShapeType, double *padfMinBound, double *padfMaxBound)
```

$GISBASE/include/grass/shapefil.h:289  def: ~/dev/external/shapelib/shpopen.c:916

## SHPOpen

```c
SHPHandle SHPAPI_CALL SHPOpen(const char *pszShapeFile, const char *pszAccess)
```

$GISBASE/include/grass/shapefil.h:267  def: ~/dev/external/shapelib/shpopen.c:219

## SHPOpenDiskTree

```c
SHPTreeDiskHandle SHPAPI_CALL SHPOpenDiskTree(const char *pszQIXFilename, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:374

## SHPOpenLL

```c
SHPHandle SHPAPI_CALL SHPOpenLL(const char *pszShapeFile, const char *pszAccess, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:268  def: ~/dev/external/shapelib/shpopen.c:251

## SHPOpenLLEx

```c
SHPHandle SHPAPI_CALL SHPOpenLLEx(const char *pszShapeFile, const char *pszAccess, const SAHooks *psHooks, int bRestoreSHX)
```

$GISBASE/include/grass/shapefil.h:270  def: ~/dev/external/shapelib/shpopen.c:602

## SHPRestoreSHX

```c
int SHPAPI_CALL SHPRestoreSHX(const char *pszShapeFile, const char *pszAccess, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:274  def: ~/dev/external/shapelib/shpopen.c:623

## SHPRewindObject

```c
int SHPAPI_CALL SHPRewindObject(const SHPHandle hSHP, SHPObject *psObject)
```

$GISBASE/include/grass/shapefil.h:308  def: ~/dev/external/shapelib/shpopen.c:2856

## SHPSetFastModeReadObject

```c
void SHPAPI_CALL SHPSetFastModeReadObject(SHPHandle hSHP, int bFastMode)
```

$GISBASE/include/grass/shapefil.h:284  def: ~/dev/external/shapelib/shpopen.c:897

## SHPTreeAddShapeId

```c
int SHPAPI_CALL SHPTreeAddShapeId(SHPTree *hTree, SHPObject *psObject)
```

$GISBASE/include/grass/shapefil.h:359

## SHPTreeTrimExtraNodes

```c
void SHPAPI_CALL SHPTreeTrimExtraNodes(SHPTree *hTree)
```

$GISBASE/include/grass/shapefil.h:361

## SHPWriteHeader

```c
void SHPAPI_CALL SHPWriteHeader(SHPHandle hSHP)
```

$GISBASE/include/grass/shapefil.h:311  def: ~/dev/external/shapelib/shpopen.c:62

## SHPWriteObject

```c
int SHPAPI_CALL SHPWriteObject(SHPHandle hSHP, int iShape, const SHPObject *psObject)
```

$GISBASE/include/grass/shapefil.h:294  def: ~/dev/external/shapelib/shpopen.c:1323

## SHPWriteTree

```c
int SHPAPI_CALL SHPWriteTree(SHPTree *hTree, const char *pszFilename)
```

$GISBASE/include/grass/shapefil.h:357

## SHPWriteTreeLL

```c
int SHPAPI_CALL SHPWriteTreeLL(SHPTree *hTree, const char *pszFilename, const SAHooks *psHooks)
```

$GISBASE/include/grass/shapefil.h:384

