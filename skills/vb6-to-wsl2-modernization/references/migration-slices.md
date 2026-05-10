# Migration Slices

## Good First Slice

Use the first slice to prove architecture and tooling. After it passes, continue to the next slice immediately unless the user explicitly asked for only that slice.

1. One simple table/entity.
2. One legacy add/list/update workflow.
3. EF Core model and migration.
4. API endpoints.
5. React list and edit form.
6. Tests around the service.

## Business App Slice Order

1. Authentication/current user.
2. Master data or primary entity CRUD.
3. Search and pagination.
4. Status transitions.
5. Money/date calculations.
6. Reports and exports.
7. Admin-only maintenance.
8. Secondary dialogs, confirmations, and edge-case workflows.
9. Reports, printing replacements, and import/export.
10. Final parity pass against the inventory and ledgers.

## Compatibility Ledger Columns

- Source file.
- Source procedure/control.
- Legacy behavior.
- Target file/method/component.
- Parity status.
- Tests.
- Deferred cleanup.
- Status: migrated, partial, user-deferred, blocked, or not applicable.

## Semantic Ledger Columns

- Source file.
- Construct: `On Error`, `Collection`, `Option Base`, `Variant`, default property, DAO cursor, etc.
- Legacy behavior.
- Modern decision.
- Test or verification.
- Risk if wrong.

## Remaining-Work Ledger Columns

- Legacy item.
- Why it remains.
- Owner/next action.
- Blocking dependency, if any.
- User decision if deferred.
