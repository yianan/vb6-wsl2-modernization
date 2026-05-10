# VB6 File Patterns

## Project Files

- `.vbp`: project source of truth. Parse `Form=`, `Module=`, `Class=`, `Object=`, `Reference=`, `Startup=`, `Name=`, `Title=`, and `ExeName32=`.
- `.vbg`: project group. Use to find multiple related `.vbp` projects.
- `.vbw`: workspace layout. Usually not important for migration.

## Source Files

- `.frm`: UI declaration plus code-behind. Binary resources may live in matching `.frx`.
- `.bas`: standard module. Often contains globals, startup, shared functions, Win32 declarations, and data access.
- `.cls`: class module. May represent domain objects, COM classes, or interfaces.
- `.ctl`: user control. Treat as reusable UI component plus code.

## Risk Patterns

- `Declare Function` / `Declare Sub`: Win32 interop.
- `CreateObject`, `GetObject`: COM automation.
- `WithEvents`: event source that needs explicit C# event/subscription mapping.
- `Attribute VB_PredeclaredId = True`: default instance behavior.
- `On Error Resume Next`: hidden failure paths.
- `App.Path`: replace with configuration/content-root paths.
