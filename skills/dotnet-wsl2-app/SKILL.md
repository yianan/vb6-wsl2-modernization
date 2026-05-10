---
name: dotnet-wsl2-app
description: Build, run, and verify migrated .NET applications fully inside WSL2. Use when an agent or coding assistant needs to scaffold or maintain ASP.NET Core, Web API, EF Core, SQLite/PostgreSQL, React/TypeScript, Vite, test projects, local .NET SDK setup, launch profiles, ports, database migrations, and developer run instructions for Linux/WSL2 rather than Windows-only WinForms, WPF, COM, or VB6 runtimes.
---

# .NET WSL2 App

## Workflow

1. Confirm the target is Linux-runnable. ASP.NET Core, class libraries, console apps, workers, EF Core, and React frontends are good fits. WinForms, WPF, VB6, COM/ActiveX, and Access OLEDB are Windows-only concerns.
2. Check `dotnet --info`. If the system CLI is broken, prefer a local SDK installed with `dotnet-install.sh` and call it by absolute path.
3. Scaffold backend and frontend as separate projects unless the repo already has a preferred structure.
4. Use SQLite for first-pass local parity unless the user requests PostgreSQL or SQL Server.
5. Check `node --version` and `npm --version` before scaffolding React/Vite. Use a local Node LTS/current runtime when WSL has `node` without `npm`, an old distro package, or an engine mismatch.
6. Run builds/tests from WSL2 and keep generated paths Linux-friendly.
7. Start local dev servers only after implementation is ready to try.
8. Keep verification running after each slice and at the end of the whole migration. Passing one slice is a checkpoint, not a finish line, unless the user explicitly scoped the task to that slice.
9. Restart long-running API servers after backend endpoint/service changes before smoke testing. Frontend dev servers may hot reload, but backend processes usually need a fresh run.

## Recommended Stack

For VB6 app modernization that must run in WSL2:

- Backend: ASP.NET Core Web API on current LTS .NET.
- Data: EF Core with SQLite for local demo or PostgreSQL for server-like behavior.
- Frontend: Vite + React + TypeScript.
- Tests: xUnit or NUnit for backend; Vitest/React Testing Library for frontend when useful.

## Environment Rules

- Do not target WinForms or WPF when the resultant app must run fully in WSL2.
- Do not use Access OLEDB/JET/ACE providers in WSL2 runtime code.
- Do not depend on COM registration, OCX controls, or Windows registry APIs in the migrated app.
- Keep connection strings in appsettings or environment variables.
- Prefer `/mnt/c/...` only for shared workspace access; app paths should be configurable and Linux-safe.
- Expect package installs under `/mnt/c` to be slower than the native Linux filesystem. If installs hang, verify the process is alive, upgrade the local runtime if engine warnings appear, and rerun with quieter npm settings before changing app code.
- Prefer absolute local SDK/runtime paths in runbooks when the system `dotnet`, `node`, or `npm` is broken or mixed across package sources.

## Verification

Run the smallest meaningful set after each slice and the full set before completion:

```bash
dotnet restore
dotnet build
dotnet test
dotnet ef database update
dotnet run
```

For frontend:

```bash
npm install
npm run build
npm test -- --run
npm run dev
```

Adjust commands to the repo's actual package manager and scripts.

For migrated web/API apps, add a small live smoke pass after build/test:

- Login/authentication.
- Public form submission, if present.
- Create/update/delete for each migrated entity.
- Status, permission, section, or other workflow-specific toggles.
- Money, balance, quantity, or total mutation rules.
- Password confirmation and account-change routes.

## Test Types

- Domain/application unit tests: money, validation, status transitions, role checks, and VB6 semantic hazards.
- Data/service integration tests: EF Core CRUD, search, paging, uniqueness, deletes, and seeded data.
- API smoke tests: representative `curl` or HTTP client calls against the running app.
- Frontend compile/lint tests: `tsc`, `npm run lint`, and `npm run build`.
- UI workflow checks: browser verification for startup screen, modal flows, visible row actions, and role-gated screens.
- Regression tests for discovered migration mistakes, especially public/private entry points and helper-form behavior.

## Local Node

When the system Node/npm is missing or too old, use a local runtime:

```bash
curl -fsSL https://nodejs.org/dist/v24.11.1/node-v24.11.1-linux-x64.tar.xz -o node.tar.xz
mkdir -p .node
tar -xJf node.tar.xz -C .node --strip-components=1
PATH="$PWD/.node/bin:$PATH" node --version
PATH="$PWD/.node/bin:$PATH" npm --version
```

Use that `PATH` prefix for `npm install`, `npm run build`, and `npm run dev`.

## Resources

- `references/wsl2-dotnet-notes.md`: WSL2-specific .NET and frontend notes.
- `references/testing-and-runbook.md`: detailed WSL2 build, test, run, and smoke-test guidance.
