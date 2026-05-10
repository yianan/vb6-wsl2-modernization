# VB6 To C# Logic Patterns

## Common Replacements

- `Public Sub Foo()` -> service method or controller action only if it is pure orchestration.
- `Function Foo() As Collection` -> `IReadOnlyList<T>` or paged result.
- `MsgBox` in business logic -> result object with code/message.
- `Unload Form` / `Form.Show` -> frontend route/action outcome.
- `Date` -> injectable clock when tests need deterministic behavior.
- `Val`, `CInt`, `CLng`, `CCur` -> explicit parsing/conversion with culture decisions.
- `Optional page As Integer = 1` -> optional parameter or request DTO default.
- `For i = 1 To items.Count` over a VB `Collection` -> `foreach` where possible, or `for (var i = 0; i < items.Count; i++)`.
- `If rs.BOF And rs.EOF Then` -> `if (!await query.AnyAsync())` or null result checks.
- `Recordset.MoveLast` just to get `RecordCount` -> database count query, not materializing all rows.
- `IIf(condition, a, b)` -> C# conditional operator, but remember VB `IIf` evaluates both branches.
- `IsNull(value)` -> nullable check, `value is null`, or database null handling.

## Error Handling

- `On Error GoTo ErrorHandler` with generic message often means validation is missing. Replace with explicit validation before persistence.
- Preserve the user-visible message initially, but log or expose structured error details internally.
- Do not translate every `ErrorHandler:` block to `catch (Exception)`. Identify the expected exception and recover only from that.

## State

- Module globals should become dependencies or explicit request/session state.
- Current-user globals should become authentication context or scoped current-user service.
