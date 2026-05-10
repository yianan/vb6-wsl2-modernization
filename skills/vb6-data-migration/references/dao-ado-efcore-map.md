# DAO/ADO To EF Core Map

## DAO

- `Database` -> `DbContext`.
- `TableDef` / `CreateField` -> entity configuration and EF migration.
- `Recordset` -> `DbSet<T>` query result or tracked entity.
- `QueryDef` with parameters -> LINQ with variables or parameterized SQL.
- `dbOpenTable` -> table query; avoid table locking assumptions unless source depends on them.
- `MoveFirst`/`MoveNext` loops -> `foreach` over materialized query results, async streams, or paged DTOs.
- `MoveLast` solely for `RecordCount` -> `CountAsync`.
- `Edit`/field assignment/`Update` -> load tracked entity, assign properties, `SaveChangesAsync`.
- `Delete` -> `Remove` and `SaveChangesAsync`.

## ADO

- `ADODB.Connection` -> provider connection owned by EF Core or `DbConnection`.
- `ADODB.Command` -> LINQ, compiled query, or parameterized command.
- `ADODB.Recordset` -> typed DTO/entity result.
- `ADODB.Stream` -> `Stream`, `FileStream`, `MemoryStream`, or encoding-aware reader/writer.

## Query And Paging Compatibility

VB6 apps often expose one-based page numbers but use zero-based offsets internally:

```vb
startIndex = (page - 1) * 23
rs.Move startIndex
```

Use:

```csharp
var page = Math.Max(1, request.Page);
var items = await query.Skip((page - 1) * pageSize).Take(pageSize).ToListAsync();
```

Return one-based display metadata (`startIndex`, `stopIndex`, `page`, `pages`) if users saw it in the old UI.

## Error Handling In Data Code

- Replace generic `On Error GoTo ErrorHandler` around `AddNew` with validation before persistence and narrow catches around database failures.
- Translate duplicate-user or duplicate-key behavior into explicit uniqueness checks plus database unique indexes.
- Do not catch all EF exceptions in repositories; let unexpected failures propagate to API/global error handling.

## Access Export

In WSL2, install when allowed:

```bash
sudo apt-get update
sudo apt-get install -y mdbtools
mdb-tables file.mdb
mdb-schema file.mdb sqlite
mdb-export file.mdb TableName
```

For `.accdb`, verify support on the actual file. If `mdbtools` fails, use Windows Access, ODBC, PowerShell, or a small .NET/Windows export utility later.
