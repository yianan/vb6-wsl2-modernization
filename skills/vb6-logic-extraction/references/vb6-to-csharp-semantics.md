# VB6 To C# Semantics

## Error Handling

VB6/VBA-style `On Error` is unstructured; C# exception handling is structured.

### `On Error GoTo Handler`

Legacy shape:

```vb
On Error GoTo ErrorHandler
amount = CCur(txtPayment.Text)
SavePayment amount
Exit Sub
ErrorHandler:
MsgBox "Invalid payment."
```

C# migration:

```csharp
if (!decimal.TryParse(paymentText, out var amount))
{
    return Result.Invalid("Invalid payment.");
}

try
{
    await payments.SaveAsync(amount, cancellationToken);
    return Result.Success();
}
catch (DbUpdateException ex)
{
    logger.LogWarning(ex, "Payment save failed");
    return Result.Failed("Unable to save payment.");
}
```

Rules:

- Prefer explicit validation before `try`.
- Catch specific exceptions only when the app can recover or return a useful result.
- Use `finally` or `using` for cleanup that VB placed after a handler.
- Preserve stack traces with `throw;`, not `throw ex;`.
- Let unexpected exceptions propagate to the API/global error handler.

### `On Error Resume Next`

Legacy shape:

```vb
On Error Resume Next
Set obj = CreateObject("Some.Component")
If Err.Number <> 0 Then
    Err.Clear
End If
```

C# migration:

```csharp
try
{
    component = factory.Create();
}
catch (COMException ex)
{
    logger.LogInformation(ex, "Optional legacy component unavailable");
    component = null;
}
```

Rules:

- Scope the `try` to the single statement or operation that may fail.
- Translate `Err.Number` branches into specific exception or result handling.
- If the original code ignores errors, decide whether the modern app should report a warning, use a fallback, or remove the optional behavior.

## Arrays And Bounds

VB6/VBA arrays can be zero-based, one-based, or explicitly bounded:

```vb
Option Base 1
Dim values(10)
Dim grades(1 To 12)
For i = LBound(grades) To UBound(grades)
```

C# arrays and lists are zero-based. Migration options:

- Normalize to zero-based and adjust loops.
- Use a dictionary when the index is a domain key, such as grade level 1-12.
- Preserve user-visible page numbers as one-based even when internal offsets are zero-based.

Avoid direct translations like `for (var i = 1; i <= values.Length; i++)` unless index 1 is intentionally unused.

## ReDim And ReDim Preserve

`ReDim` replaces array storage. `ReDim Preserve` keeps existing values but is constrained by dimension behavior.

C# migrations:

- Prefer `List<T>` for growing one-dimensional arrays.
- Use `Array.Resize(ref values, newLength)` only for simple arrays.
- For multidimensional dynamic data, prefer `List<T>`, jagged arrays, or typed models.
- Preserve legacy resize side effects only when callers observe them.

## Collection

VB `Collection` is 1-based for numeric indexing; .NET generic collections are 0-based.

Legacy:

```vb
For i = 1 To users.Count
    Debug.Print users(i).Name
Next
```

C#:

```csharp
foreach (var user in users)
{
    logger.LogDebug("{Name}", user.Name);
}
```

If code uses collection keys, migrate to `Dictionary<string, T>` or a typed lookup.

## Default Properties

VB6 often permits implicit default properties:

```vb
txtName = "Ada"
List1.AddItem rs!username
value = collection("users")
```

C# should be explicit:

```csharp
txtName.Text = "Ada";
users.Add(record.Username);
var value = collection["users"];
```

During migration, infer the missing member from the control type and context.

## Variants, Nulls, Empty, Nothing

- `Nothing` on objects -> `null`.
- `Null` from database fields -> nullable value/reference types.
- `Empty` or uninitialized `Variant` -> inspect usage; often maps to `null`, default value, or missing input.
- `IsNull(rs!field)` -> null-coalescing or nullable handling.
- Enable nullable reference types in new C# projects and annotate optional data explicitly.

## Numeric And Date Conversions

- VB `Currency` -> C# `decimal`.
- VB `Integer` is 16-bit in VB6; prefer C# `int` unless overflow compatibility matters.
- VB `Long` is 32-bit in VB6; C# `long` is 64-bit. Map VB6 `Long` to C# `int` when preserving storage size.
- `CInt`, `CLng`, `CCur`, `CDate` may throw. Use `TryParse` for user input.
- `Date` -> `DateTime`; use `DateOnly` only if time is impossible and persistence/API choices support it.

## Sources

- Microsoft Learn: On Error statement; Resume statement; C# exception handling; .NET exception best practices; Option Base; LBound; ReDim; Visual Basic Collection; Option Explicit; nullable reference types with EF Core.
