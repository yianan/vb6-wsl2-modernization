---
name: vb6-data-migration
description: Migrate classic VB6 data access to modern .NET data layers. Use when an agent or coding assistant needs to convert DAO, ADO, Access .mdb/.accdb, Recordset, QueryDef, DataEnvironment, SQL strings, schema creation code, or VB6 CRUD routines into C# models, EF Core DbContext, migrations, repositories/services, SQLite/PostgreSQL/SQL Server targets, and WSL2-runnable data workflows.
---

# VB6 Data Migration

## Workflow

1. Inventory the data surface first. Prefer the `vb6-inventory` skill if it has not already been used.
2. Identify source style: DAO, ADO, bound controls, raw SQL strings, DataEnvironment, or direct Access schema creation.
3. Extract the schema from source code and database files:
   - For code-created Access databases, map every `CreateTableDef`, `CreateField`, index, default, and seed row.
   - For `.mdb` files in WSL2, recommend `mdbtools` for inspection/export.
   - For `.accdb`, note that `mdbtools` support can be limited; fall back to Windows Access/ODBC export when needed.
4. Choose the WSL2 target. Prefer SQLite for a representative migration unless the existing app clearly needs server database behavior.
5. Create C# entities and EF Core configuration from the schema before porting UI.
6. Port data operations into services/repositories with async methods where practical.
7. Add focused tests around CRUD, filtering, pagination, totals, and legacy edge cases.
8. Preserve observable data behavior, but do not preserve DAO cursor mechanics unless the UI depends on them.
9. Continue through all data-access routines slice by slice until every DAO/ADO/bound-data behavior is migrated, explicitly deferred by the user, blocked with a concrete reason, or recorded as not applicable. Do not stop at the first passing slice unless the user asks for a checkpoint only.

## Mapping Rules

- `dbLong` with `dbAutoIncrField` -> integer primary key with identity/autoincrement.
- `dbText` -> `string`; infer max length only when VB6 or Access schema exposes it.
- `dbInteger` -> `short` or `int`; prefer `int` unless compatibility requires `short`.
- `dbBoolean` -> `bool`.
- `dbCurrency` -> `decimal` with explicit precision.
- `dbDate` -> `DateTime` or `DateOnly`; use `DateTime` when legacy code mixes date and time.
- `Recordset.AddNew` / `.Edit` / `.Update` -> EF tracked entity insert/update.
- `QueryDef.Parameters` -> parameterized LINQ or `FromSqlInterpolated`, never string concatenation.
- Module-level `Public db`/`rs` -> scoped services, not static mutable state.
- `Recordset.MoveLast` followed by `RecordCount` -> `CountAsync`.
- `Recordset.Move startIndex` / manual `MoveNext` paging -> `Skip`/`Take`, preserving one-based page numbers at the API/UI boundary.
- `BOF And EOF` empty checks -> `AnyAsync`, `FirstOrDefaultAsync`, or null checks.
- `rs.Filter = "..."` -> composed LINQ predicates or parameterized SQL.
- `IsNull(rs!field)` -> nullable entity property or null coalescing.
- DAO table names and column names should be preserved initially with EF table/column mapping, then optionally renamed behind DTOs.
- If legacy CRUD routines combine validation with persistence, move the validation into application/data services so API clients and React screens cannot bypass it.
- If a representative VB6 sample creates its Access database at startup and ships no data file, seed only the source-defined rows and document that real data import is not applicable until a database export is supplied.
- If source code stores passwords in the user table, preserve enough for parity tests but record hashing and session management as a production hardening task.

## WSL2 Defaults

Use SQLite for first runnable migration:

- Provider package: `Microsoft.EntityFrameworkCore.Sqlite`
- DB file location: app-configurable path under the migrated app, not the original VB6 source folder.
- Migrations: checked in with the C# project.
- Seed data: model builder seed or explicit startup seeding, depending on whether seed values are static.

Use PostgreSQL when the app needs concurrency, multi-user deployment, richer reporting, or server-style operations.

## Validation

- Compare legacy schema names to entity/table names in a mapping table.
- Write tests for every legacy function that returns rows, changes money, updates status, or deletes records.
- Smoke test every migrated mutating endpoint after a service change: create, update, delete, status/permission toggles, account changes, and money updates.
- Keep user-facing behavior compatible first; modernize names and architecture after parity is visible.

## Resources

- `references/dao-ado-efcore-map.md`: detailed DAO/ADO to EF Core mapping notes.
