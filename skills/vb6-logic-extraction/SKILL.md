---
name: vb6-logic-extraction
description: Extract business logic from classic VB6 forms, modules, and classes into testable C# services. Use when an agent or coding assistant needs to port VB6 event-handler logic, validation, calculations, authentication, authorization, pagination, status transitions, money/accounting logic, module globals, default form instances, or class property bags into clean .NET domain models, application services, and unit tests.
---

# VB6 Logic Extraction

## Workflow

1. Separate UI mechanics from business behavior. Event handlers often contain both.
2. Build a behavior inventory: inputs read from controls, data calls made, state changed, messages shown, and navigation triggered.
3. Convert VB6 classes with only properties into C# records/classes first. Preserve field names through a mapping table.
4. Move calculations, validations, permissions, and status transitions into C# services with explicit inputs and outputs.
5. Replace `MsgBox`, `Unload`, `Show`, and direct control updates with result objects that the UI layer can interpret.
6. Add tests before or immediately after each extracted service.
7. Read `references/vb6-to-csharp-semantics.md` before translating `On Error`, arrays, `Collection`, `Variant`, default properties, or late-bound code.
8. Continue extracting behavior until all procedures in the selected workflow and then all remaining workflows are migrated, explicitly deferred by the user, blocked with a concrete reason, or marked not applicable. A slice is a unit of progress and verification, not a reason to stop.

## Porting Rules

- Preserve behavior before improving design.
- Treat `On Error GoTo` as a clue to validation and expected failure modes.
- Replace global module state with dependency injection, scoped services, or explicit state objects.
- Replace VB6 `Collection` with `List<T>` or typed result objects.
- Replace `Currency` with `decimal`, not `double`.
- Preserve one-based paging behavior when users could observe page numbers.
- Avoid hiding legacy decisions in controllers/components; put them in named services.
- Preserve sensitive-action checks as application/API behavior. A VB6 password-confirmation dialog should become an explicit service/API operation, not only a frontend prompt.
- Preserve capping, balance, and "already complete" rules close to the service that mutates money or quantities, even if the frontend also previews the result.
- Keep role and permission changes explicit. If a VB6 checkbox changed a user's role or capability, model it as a named operation or well-validated update.
- Convert `On Error GoTo` by intent: validation errors become explicit checks, recoverable infrastructure failures become narrow `try`/`catch`, cleanup becomes `finally` or `using`, and unexpected failures should propagate.
- Convert `On Error Resume Next` as statement-scoped tolerance. Do not translate it into a broad catch around an entire method.
- Convert one-based VB `Collection` access and `For i = 1 To Count` loops carefully. C# `List<T>` and arrays start at 0.
- Convert VB arrays only after checking `Option Base`, explicit `lower To upper` bounds, `LBound`, `UBound`, and `ReDim Preserve`.
- Convert default properties explicitly: `.Text`, `.Value`, `.Caption`, `.SelectedItem`, or `.Item(...)` as appropriate.
- Convert `Currency` to `decimal`, `Date` to `DateTime` or `DateOnly`, and `Variant` to a specific union/DTO/object only after observing all uses.

## Output Pattern

For each migrated behavior, produce:

- Legacy source reference: file/procedure.
- C# target: entity, service, method, and tests.
- Compatibility notes: differences, assumptions, and deferred cleanup.
- UI contract: what the frontend receives and how errors/statuses are represented.
- Remaining legacy procedures in the same workflow and the next slice to migrate.

## Test Guidance

Prioritize tests for:

- Money and fee calculations.
- Authentication and role checks.
- Search, filtering, and pagination.
- Add/update/delete workflows.
- Status transitions such as enrolled/not enrolled.
- Money, balance, quantity, or completion workflows.
- Current-user password confirmation before destructive or privileged actions.

## Resources

- `references/vb6-to-csharp-patterns.md`: common VB6 logic patterns and C# replacements.
- `references/vb6-to-csharp-semantics.md`: detailed rules for exceptions, arrays, collections, default properties, nulls, variants, and numeric/date conversions.
