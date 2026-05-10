# VB6 Semantic Hazards

Use this checklist during inventory. These are not syntax problems; they are behavior traps.

## Error Flow

- `On Error GoTo Handler`: unstructured control flow. Find every `Exit Sub`, `Exit Function`, `Resume`, and `Resume Next`.
- `On Error Resume Next`: statement-level failure tolerance. In C#, do not wrap a large block in `catch`; isolate the specific operation that can fail and inspect the result.
- `Err.Number`, `Err.Description`, `Err.Source`: legacy error object. Map to specific exception types, validation failures, or result codes.
- `On Error GoTo 0`: disables the current handler. Note where normal exception propagation resumes.

## Indexing

- `Collection.Item(1)` and `For i = 1 To Collection.Count`: VB collection indexes are 1-based. C# `List<T>` is 0-based.
- `Option Base 1`: changes the default lower bound for arrays declared without an explicit lower bound in that module.
- `Dim values(1 To 10)`: explicit lower bound. Preserve the domain meaning, or normalize indexes and adjust loops.
- `LBound`/`UBound`: loops may intentionally honor non-zero lower bounds.

## Dynamic Typing

- Missing `Option Explicit`: undeclared names become implicit variables in VB6/VBA-like code. Inventory misspellings and infer types from usage before porting.
- `Variant`: inspect all assigned values. Prefer a real C# type or a discriminated/DTO shape; avoid `object` unless the value is truly heterogeneous.
- Default properties: `TextBox1 = "x"` may mean `TextBox1.Text = "x"`. Make the target property explicit.

## Data/UI Coupling

- Bound controls and `Recordset` navigation (`MoveNext`, `MovePrevious`, `BOF`, `EOF`) often mix UI state with data access.
- Default form instances and public module variables often represent application/session state.
- `App.Path` should become configuration/content-root paths in a WSL2 app.

## Sources

- Microsoft Learn: On Error statement, Resume statement, Option Base statement, LBound function, Visual Basic Collection class, Option Explicit statement.
