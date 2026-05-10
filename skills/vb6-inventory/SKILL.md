---
name: vb6-inventory
description: Inventory classic Visual Basic 6 projects before migration. Use when an agent or coding assistant needs to inspect .vbp, .frm, .bas, .cls, .ctl, .res, .frx, .mdb, or .accdb files; identify forms, controls, modules, classes, COM references, DAO/ADO usage, data files, procedures, event handlers, and migration risks before converting VB6 to C#, .NET, React, TypeScript, EF Core, SQLite, PostgreSQL, or another modern stack.
---

# VB6 Inventory

## Workflow

1. Locate the project entry points: `.vbp`, `.vbg`, README files, database files, and any compiled `.exe` artifacts.
2. Run `scripts/inventory_vb6_project.py <path>` when Python is available. Use `--json` if another tool or agent will consume the result.
3. Read the `.vbp` files directly after running the script. The script summarizes, but the `.vbp` is the source of truth for forms, modules, classes, startup object, and COM references.
4. Inspect `.frm` files as two regions: declarative UI before the first procedure, and code-behind from the first `Sub`, `Function`, or `Property` onward.
5. Classify the migration surface into UI, data access, business logic, platform dependencies, resources, semantic hazards, and unknowns.
6. Produce an inventory report before making code changes.
7. Keep the inventory current as each migration slice lands. Do not treat the first inventory as final when later source files reveal new behavior.
8. Before final completion, run a call-chain sweep for `Form.Show`, modal helper forms, menu handlers, double-click handlers, timer handlers, and `Unload` flows. Secondary forms often contain delete, password confirmation, payment, page navigation, and role-management behavior.

## Report Shape

Use this structure unless the user asks for a different format:

- Project summary: app type, startup object, source size, likely runtime requirements.
- VB6 assets: `.vbp`, `.frm`, `.bas`, `.cls`, `.frx`, `.res`, `.mdb`/`.accdb`, compiled binaries.
- UI map: forms, MDI/forms, key controls, menus, tab controls, list/grid controls, event handlers.
- Workflow map: public entry points, staff/admin entry points, modal confirmations, selection dialogs, and helper dialogs.
- Data map: DAO, ADO, DataEnvironment, Access files, SQL strings, schema creation code, CRUD operations.
- Logic map: domain classes, shared modules, validation, calculations, authentication, stateful globals.
- Platform risks: OCX/ActiveX controls, Win32 APIs, COM type libraries, printer/device/registry/file-system calls.
- Semantic hazards: `On Error`, `Resume`, `Err`, `Option Base`, `LBound`/`UBound`, `ReDim Preserve`, `Collection`, default properties, implicit variables, `Variant`, date/currency conversion, and one-based UI indexes.
- Suggested migration slices: safest order for porting to a WSL2-runnable target.
- Completion tracking: migrated, partially migrated, deferred by user, blocked, or not yet migrated.

## VB6 Heuristics

- Treat `Object=` and `Reference=` lines in `.vbp` as dependency risks.
- Treat `.frx` files as binary resources tied to forms. Do not delete them unless the form no longer needs embedded images/icons.
- DAO usually appears as `Database`, `Recordset`, `QueryDef`, `OpenDatabase`, `CreateDatabase`, or `OpenRecordset`.
- ADO usually appears as `ADODB.Connection`, `ADODB.Recordset`, `Command`, `Provider=`, or `ConnectionString`.
- VB6 form coordinates use twips by default. Preserve layout intent, not exact twip values, when the target is web UI.
- VB6 default form instances and public module globals often hide application state. Call these out explicitly.
- Startup object and first shown form determine whether a workflow is public or staff-only. Preserve that access model intentionally when moving to a web shell.
- Selection/helper forms are part of the workflow, even when they contain little layout. Inspect double-click handlers and button handlers that open them.
- Treat `On Error Resume Next` as a warning that legacy code may intentionally ignore individual failing statements.
- Treat `On Error GoTo` plus broad `ErrorHandler:` blocks as behavior to characterize, not as a direct `catch (Exception)` translation.
- Treat `Option Base`, explicit array bounds such as `1 To 10`, and `Collection` indexes as off-by-one risks.
- Treat missing `Option Explicit` as a risk for implicit `Variant` variables and misspellings.

## Resources

- `scripts/inventory_vb6_project.py`: quick static inventory for VB6 projects.
- `references/vb6-file-patterns.md`: file and pattern guide for manual follow-up.
- `references/vb6-semantic-hazards.md`: migration hazards that require human attention before translation.
