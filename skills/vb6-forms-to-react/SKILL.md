---
name: vb6-forms-to-react
description: Convert classic VB6 forms into React TypeScript user interfaces. Use when an agent or coding assistant needs to migrate .frm files, VB6 controls, menus, tabs, MDI screens, ListView/MSFlexGrid/DataGrid controls, masked inputs, date pickers, validation, and event handlers into React components, routes, forms, TypeScript models, API clients, and WSL2-runnable frontend workflows.
---

# VB6 Forms To React

## Workflow

1. Inventory each `.frm`: caption, form type, menus, controls, layout groups, data-bound fields, and event handlers.
2. Identify the user workflow represented by the form before translating controls.
3. Create a screen mapping table before coding: VB6 form/dialog/control group -> route/page/tab/modal/component/action/API.
4. Design React screens around tasks, not around exact VB6 twip positions.
5. Create TypeScript models from the migrated API contracts, not directly from UI control names.
6. Convert event handlers into component actions that call API clients or local form state helpers.
7. Preserve validation timing when it affects behavior, but use modern UI patterns for display.
8. Verify responsiveness at desktop and mobile widths when the app is web-targeted.
9. Read event-handler code for semantic hazards before porting UI: `On Error`, default properties, 1-based `ListView` indexes, implicit `.Text`/`.Value`, and global form state.
10. Migrate forms workflow by workflow until every user-facing VB6 form/dialog/menu path is represented, explicitly deferred by the user, blocked with a concrete reason, or marked not applicable. Do not stop after the first usable React screen unless the user requested only a prototype.
11. Revisit small helper forms after the main screen works. Password confirmations, page jump dialogs, selection forms, and payment prompts are easy to miss but often define real business behavior.

## UI Mapping

- VB6 Form/MDIForm -> React route/page or layout shell.
- Frame -> fieldset, section, or grouped component.
- TextBox -> controlled input.
- ComboBox/ListBox -> select/combobox component.
- CheckBox/OptionButton -> checkbox/radio group.
- CommandButton -> button with explicit action handler.
- SSTab/TabStrip -> tabs.
- ListView/MSFlexGrid/DataGrid -> data table with pagination/sort/search as needed.
- MaskEdBox -> typed input with validation and formatting.
- DTPicker/MonthView -> date input/date picker.
- Menu -> app navigation or page action menu.
- Default form instances -> React route state, context, or API-backed current-user state.
- `MsgBox` -> inline alert, toast, dialog, or API error response depending on whether it blocks workflow.
- `Unload`/`Show` -> route transition, modal state, or panel visibility.
- `ListView.SelectedItem.SubItems(1)` -> typed row object. Avoid preserving fragile column-position indexes inside React.
- `InputBox` or tiny modal forms -> inline control, browser prompt, or custom dialog. Preserve validation and blocking behavior even if the visual design changes.
- Public startup form -> unauthenticated route/form unless the user explicitly chooses to change access.
- Login or helper form shown with `Show vbModal` -> modal/dialog or explicit route transition. Do not make it permanently visible alongside the main workflow unless the source did that or the user requests a redesign.
- Staff/admin tab gating -> route/tab permissions plus backend authorization or confirmation checks for sensitive actions.

## Design Guidance

- Keep operational apps dense, clear, and fast to scan.
- Avoid recreating VB6 pixel layout when a modern grouped form or table is clearer.
- Keep labels near inputs and preserve required/optional semantics.
- Use accessible controls and visible validation messages.
- Keep direct navigation affordances when users had them in VB6, such as first/previous/next/last plus a "go to page" dialog.
- Prefer React Hook Form plus schema validation when the migrated app already has complex form validation.

## Integration

Use generated or hand-written API clients against the .NET backend. Keep API concerns out of presentational components.

When a VB6 handler both reads controls and mutates data, split it:

- Form component gathers and validates user input.
- API client sends typed request.
- Backend service owns business rules.
- Component renders result or error.

Recommended frontend stack for WSL2 migrations:

- Vite
- React
- TypeScript
- React Router
- TanStack Query or simple typed fetch clients
- A small component system chosen by the existing repo or user preference

## Resources

- `references/control-event-map.md`: common VB6 control and event mappings.
- `references/form-workflow-map.md`: detailed guidance for mapping VB6 screens, dialogs, tabs, and helper forms to web UI.
