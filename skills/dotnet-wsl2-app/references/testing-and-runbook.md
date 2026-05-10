# WSL2 .NET Build, Test, And Runbook

Use this for migrated VB6-to-.NET/React apps that must run fully inside WSL2.

## Recommended Versions

- Prefer current .NET LTS for durable projects. A current STS/current SDK is fine for demos if already installed and supported by dependencies.
- Use ASP.NET Core Web API for backend runtime.
- Use EF Core with SQLite for local representative migrations; PostgreSQL for multi-user/server-like behavior.
- Use a current Node LTS or known-good current Node for Vite/React. Avoid distro Node packages when `npm` is missing or engines are too old.

## Environment Checks

```bash
dotnet --info
node --version
npm --version
```

If system `dotnet` is broken or mixed across package sources, install/use a local SDK and call it by absolute path:

```bash
./.dotnet/dotnet --info
./.dotnet/dotnet build
```

If system Node is broken or too old, use a local Node runtime and prefix commands:

```bash
PATH="$PWD/.node/bin:$PATH" npm --version
```

## Backend Commands

From the migrated app root:

```bash
dotnet restore
dotnet build
dotnet test
dotnet run --project src/<App>.Api --urls http://localhost:5000
```

Use the local SDK path when needed:

```bash
/absolute/path/to/.dotnet/dotnet build <solution>
/absolute/path/to/.dotnet/dotnet test <solution>
/absolute/path/to/.dotnet/dotnet run --project src/<App>.Api --urls http://localhost:5000
```

## Frontend Commands

```bash
npm --prefix src/<App>.Web install
npm --prefix src/<App>.Web run lint
npm --prefix src/<App>.Web run build
npm --prefix src/<App>.Web run dev -- --host 127.0.0.1 --port 5173
```

Restart Vite when stale UI appears. Kill old Vite processes and start a fresh one on the expected port.

## Test Portfolio

Create tests at the right layer:

- Unit tests for extracted VB6 calculations, validation, status transitions, and permissions.
- Unit tests for VB6 semantic hazards: one-based paging, money rounding/capping, `On Error`-derived validation, null/default handling.
- Service/integration tests for EF Core CRUD, search, pagination, seed data, uniqueness, and deletes.
- API tests or smoke scripts for login, public submission, CRUD, money/status/permission mutation, password confirmation, and account changes.
- Frontend build/lint as a minimum. Add component/workflow tests when the UI has nontrivial validation or role gating.
- Browser checks for migrated form behavior: startup screen, modal login/helper dialogs, visible row actions, and responsive layouts.

## Live Smoke Checklist

After starting the backend and frontend:

1. Open the unauthenticated app and verify the startup screen matches the VB6 startup form.
2. Submit a public record if the source had public submission.
3. Log in with seed credentials.
4. List, search, page, create, edit, delete, and mutate each migrated entity.
5. Confirm money, balance, quantity, or total workflows cap/reject/update values like the source.
6. Confirm role-gated actions are visible/hidden/protected as in the source.
7. Confirm sensitive actions require password confirmation when the VB6 app required it.
8. Hard-refresh the browser after restarts and verify the served source contains the latest changed strings/classes when in doubt.
