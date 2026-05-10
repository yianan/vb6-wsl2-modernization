# VB6 WSL2 Modernization

Portable skills and plugin manifests for migrating classic Visual Basic 6 applications into WSL2-runnable modern applications.

The bundle is intentionally application-neutral. It helps an agent:

- Inventory VB6 projects, forms, modules, classes, references, resources, and data access.
- Produce a pre-coding migration design brief before implementation.
- Map VB6 forms, modal dialogs, helper forms, tabs, menus, and row actions to web UI.
- Migrate DAO/ADO/Access data access to EF Core and a WSL2-friendly database.
- Extract VB6 business logic into C# domain/application services with tests.
- Build, run, lint, test, and smoke-test ASP.NET Core plus React/TypeScript apps inside WSL2.

## Contents

- `.codex-plugin/plugin.json`: Codex plugin manifest.
- `.claude-plugin/plugin.json`: Claude Code plugin manifest.
- `skills/`: reusable migration skills and references.

## Codex Usage

Install or reference this folder as a local plugin. The plugin exposes the skills in `skills/`, with `vb6-to-wsl2-modernization` as the master workflow.

Useful starting prompt:

```text
Use the vb6-to-wsl2-modernization skill. Inventory this VB6 project, produce the pre-migration design brief, wait for approval, then migrate it to a WSL2-runnable .NET and React app.
```

## Claude Code Usage

Run Claude Code with this plugin directory:

```bash
claude --plugin-dir /path/to/vb6-wsl2-modernization
```

Then invoke namespaced skills such as:

```text
/vb6-wsl2-modernization:vb6-to-wsl2-modernization
/vb6-wsl2-modernization:vb6-inventory
/vb6-wsl2-modernization:dotnet-wsl2-app
```

## Recommended Workflow

1. Use `vb6-inventory` to inspect the full project.
2. Use `vb6-to-wsl2-modernization` to create the migration design brief.
3. Review the target screen/route map with the user before coding.
4. Migrate in workflow slices, but continue until the full app is migrated or remaining items are explicitly deferred or blocked.
5. Keep compatibility and semantic hazard ledgers current.
6. Verify with backend tests, frontend lint/build, and live WSL2 smoke checks.
