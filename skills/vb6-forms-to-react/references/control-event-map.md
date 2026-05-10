# VB6 Control/Event Map

## Controls

- `TextBox.Change` -> controlled input `onChange`.
- `TextBox.LostFocus` -> `onBlur` validation.
- `CommandButton.Click` -> button `onClick`.
- `CheckBox.Click` -> checkbox `onChange`.
- `OptionButton.Click` -> radio group `onChange`.
- `ComboBox.Click/Change` -> select/combobox change.
- `ListView.DblClick` -> row double-click or row action.
- `MSFlexGrid` / `DataGrid` -> data table.
- `Frame` -> grouped form section.
- `PictureBox` / image resources -> imported/static assets when still needed.
- `MsgBox` -> blocking dialog only when confirmation is required; otherwise inline message/toast.
- `Unload Me` -> close modal or navigate away.
- `Form.Show vbModal` -> modal dialog or dedicated route.

## Forms

- Login form -> `/login`.
- Main MDI form -> app shell/layout with navigation.
- Data-entry form -> route with create/edit modes.
- Selection dialog -> route, modal, or side panel depending on workflow.

## Event Translation

Do not port event handlers line-by-line into components. First identify:

- Which controls provide inputs.
- Which service/API call is made.
- Which fields are updated.
- Which navigation or message follows.

Then create a React action around that behavior.

## Index Safety

VB6 `ListView` subitems are position-based and commonly one-based in code:

```vb
EnrolleeLV.SelectedItem.SubItems(4)
```

Do not port this as `row[4]`. Convert each row into a typed object:

```ts
type Enrollee = { id: number; lastName: string; firstName: string }
```

Use table columns only for display.
