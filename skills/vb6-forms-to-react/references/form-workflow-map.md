# VB6 Forms To Web Workflow Map

Use this when converting `.frm` files into React screens. The goal is workflow parity, not pixel cloning.

## Mapping Table

Create a table with these columns before coding:

| VB6 source | Trigger | User role | Web target | API/service | Parity notes |
| --- | --- | --- | --- | --- | --- |
| `<StartupForm>` | App startup | Public or unauthenticated role | Public route/page | Create/query endpoint if applicable | Preserve original access |
| `<LoginForm>` | `Show vbModal` from login/menu button | Authenticated role | Modal dialog or login route | Authentication endpoint | Do not make permanently visible unless source did |
| `<MainForm>` tab/page | Successful login or menu command | Role-specific | Authenticated route with tabs/pages | Query/mutation endpoints | Preserve role gating |
| `<ConfirmationForm>` | Sensitive action | Authorized role | Modal/prompt | Confirmation/authorization endpoint | Backend must enforce/check |
| `<GotoOrFilterForm>` | Paging/filter command | Any applicable role | Pager/filter input/dialog | Query parameters | Preserve user-visible page numbering/filter behavior |

Replace the placeholder rows with the actual project rows.

## Screen Rules

- Startup form becomes the first route unless the user approves a different product flow.
- Public forms remain public unless the user explicitly changes access.
- `Show vbModal` generally becomes a modal/dialog or explicit blocking workflow.
- Helper forms are not optional. If a helper form changes data, confirms a password, filters a list, selects a record, or navigates pages, migrate that behavior.
- Tab controls become tabs only when the workflow is still naturally tabbed. Otherwise use routes or split pages.
- Selection dialogs backed by `ListView.SelectedItem` become typed row actions.
- Menu items and toolbar buttons become visible buttons, menus, or route actions. Trace every handler.
- Hidden controls can represent state or intermediate calculations. Map their purpose even if no visible UI is created.

## Web Redesign Rules

- Redesign layout for web readability, but preserve workflow entry points and blocking moments.
- Do not put secondary modal workflows permanently beside the main workflow unless the source did that or the user asks for a dashboard-like redesign.
- Keep destructive actions visible, labeled, and confirmed. If table columns can scroll, provide an action area that remains discoverable.
- Make role-gated behavior obvious: disabled tabs, protected labels, or absent controls are acceptable, but the behavior must match the source permissions.
- Use typed frontend models and row objects. Do not preserve fragile UI-column indexes.

## Verification Checklist

- Load the app unauthenticated and confirm the first screen matches the VB6 startup flow.
- Trigger every button/menu/double-click path from every form.
- Confirm modal/helper workflows appear only when triggered.
- Confirm table row actions are visible without horizontal scrolling at common desktop widths.
- Confirm mobile width does not hide critical actions.
- Hard-restart dev servers after major UI route/shell changes so stale hot-reload sessions do not mask the result.
