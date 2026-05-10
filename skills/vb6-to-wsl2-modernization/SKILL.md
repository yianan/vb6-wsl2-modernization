---
name: vb6-to-wsl2-modernization
description: Coordinate end-to-end migration of classic VB6 applications into WSL2-runnable modern apps. Use when an agent or coding assistant needs to plan or execute a VB6 to C#/.NET/React/TypeScript migration with forms, data, business logic, Access/DAO/ADO, tests, iterative slices, and a final application that runs fully in WSL2 rather than Windows-only desktop technologies.
---

# VB6 To WSL2 Modernization

## Use These Skills Together

Invoke the focused skills as needed:

1. `vb6-inventory`: understand the source project and risks.
2. `vb6-data-migration`: move DAO/ADO/Access data logic to EF Core and a WSL2 database.
3. `vb6-logic-extraction`: extract business behavior into C# services and tests.
4. `vb6-forms-to-react`: translate `.frm` workflows into React TypeScript screens.
5. `dotnet-wsl2-app`: scaffold, build, run, and verify the Linux-runnable app.

## Migration Strategy

1. Inventory first. Do not start translation until forms, modules, classes, references, data access, and binary resources are mapped.
2. Produce a pre-coding migration design brief after reading the whole VB6 project. Present it to the user before implementation unless the user has already explicitly asked to execute an existing approved plan.
3. In the design brief, show how the migrated app will appear and behave:
   - Startup screen and public/private entry points.
   - Screen/route map with each VB6 form, modal, tab, and helper dialog mapped to web UI.
   - Data model and database target.
   - API/service boundaries.
   - Behavior parity choices, intentional redesigns, and deferred Windows-only concerns.
   - Slice order, tests, smoke checks, and completion criteria.
4. Choose the target architecture:
   - Backend: ASP.NET Core Web API.
   - Frontend: React TypeScript.
   - Database: SQLite for local representative migration; PostgreSQL for richer multi-user behavior.
5. Build a thin vertical slice before porting everything:
   - One entity/table.
   - One service.
   - One API controller.
   - One React screen.
   - Tests for the extracted behavior.
6. Treat each slice as a checkpoint for design, tests, and integration. Do not stop after a slice unless the user explicitly says to pause, prototype only, or limit scope.
7. Expand by workflow, not by file extension. A VB6 form, module functions, and database routines often belong to the same migrated feature.
8. Keep moving through slices until the application is migrated end to end, or until every remaining item is explicitly deferred by the user or blocked with a documented reason.
9. Keep a compatibility ledger with source procedure, target file, parity status, and deferred improvements.
10. Add a semantic ledger for language behavior that can silently change: error handling, arrays, collections, variants, default properties, dates, currency, and nulls.
11. Run a final parity sweep after the first "working app" pass. Trace every remaining `.Show`, `Load`, modal dialog, menu item, double-click handler, and helper form before declaring the migration complete.
12. Verify representative workflows live through the API/UI boundary, not only with compilation. Include login, public entry points, CRUD, pagination, money/totals, role-gated tasks, and account/password flows when present.

## Target Shape

Prefer this structure unless the existing repo suggests otherwise:

```text
src/
  LegacyApp.Api/
  LegacyApp.Application/
  LegacyApp.Domain/
  LegacyApp.Infrastructure/
  LegacyApp.Web/
tests/
  LegacyApp.Application.Tests/
  LegacyApp.Api.Tests/
docs/
  migration/
```

Use fewer projects for a small demo if that lowers ceremony.

## Decision Rules

- Default to completing the whole migration. Use slices to reduce risk and verify continuously, not to redefine completion downward.
- If the user requires WSL2 runtime, do not choose WinForms, WPF, COM, OCX, OLEDB Access, or VB6 runtime dependencies.
- If a VB6 form is data-entry heavy, migrate it to a React route with typed form state and API calls.
- If a VB6 form is mostly reporting/listing, migrate it to a React table backed by query endpoints.
- If original behavior is unclear, preserve source references and write characterization tests around the inferred behavior.
- If the source Access database cannot be read in WSL2, derive schema from VB6 code and mark data export as a Windows follow-up.
- If VB6 uses `On Error`, translate by intent rather than syntax. Validation belongs before persistence; recoverable failures use narrow `try`/`catch`; cleanup uses `finally`/`using`; unexpected failures propagate.
- If VB6 uses `Collection`, `Option Base`, `LBound`, `UBound`, or `ReDim Preserve`, write index/bounds tests before changing loops.
- If VB6 uses DAO cursor navigation for paging, preserve one-based page numbers but implement data access with `Count`, `Skip`, and `Take`.
- If VB6 uses UI column indexes such as `SelectedItem.SubItems(7)`, replace them with typed DTOs before writing React components.
- If VB6 has both public data-entry forms and staff/admin forms, migrate both entry modes. Do not accidentally put a formerly public workflow behind staff login.
- If VB6 uses a confirmation form to authorize sensitive work, preserve the authorization check in the backend/API, not only in the React component.
- If VB6 stores plaintext passwords, keep parity only for the representative migration and explicitly record password hashing/session management as a production hardening follow-up.
- If a slice passes tests but legacy inventory still has unmigrated forms/procedures/data operations, immediately select the next highest-value slice and continue.
- If a remaining feature cannot be migrated in the current environment, record the blocker and continue with independent slices that are not blocked.

## Deliverables

For each migration slice, produce:

- Inventory update.
- C# domain/application/data changes.
- API endpoints.
- React TypeScript UI.
- Tests or a clear reason tests were not practical.
- WSL2 build/run verification.
- Live smoke verification for newly migrated user workflows.
- Updated compatibility and semantic ledgers.
- Remaining-work ledger. This should be empty, user-deferred, blocked with concrete reasons, or not applicable before the migration is called complete.

## Resources

- `references/migration-slices.md`: suggested slicing patterns for classic VB6 business apps.
- `references/pre-migration-plan.md`: required design brief structure before coding starts.
