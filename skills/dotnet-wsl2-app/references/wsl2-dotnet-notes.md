# WSL2 .NET Notes

## SDK

Prefer current LTS .NET for new migrations. If system `dotnet` is broken, install a local SDK:

```bash
curl -sSL https://dot.net/v1/dotnet-install.sh -o dotnet-install.sh
bash dotnet-install.sh --channel 10.0 --install-dir .dotnet
.dotnet/dotnet --info
```

Use the local `.dotnet/dotnet` path in commands until the system install is repaired.

## Node

Some WSL images have `node` installed without a matching `npm`, or an older Node version from distro packages. For React/Vite migrations, prefer a local Node runtime when the project reports engine warnings:

```bash
curl -fsSL https://nodejs.org/dist/v24.11.1/node-v24.11.1-linux-x64.tar.xz -o node.tar.xz
mkdir -p .node
tar -xJf node.tar.xz -C .node --strip-components=1
PATH="$PWD/.node/bin:$PATH" npm --version
```

If `npm install` appears stuck under `/mnt/c`, check `ps` and `node_modules` growth. Windows-mounted filesystems can be slow for many small files. Prefer a native Linux workspace for large frontend dependency trees when possible.

## Runtime Constraints

- ASP.NET Core runs well in WSL2.
- React/Vite runs well in WSL2.
- EF Core with SQLite/PostgreSQL runs well in WSL2.
- WinForms/WPF are Windows desktop technologies.
- VB6, OCX controls, and COM registration are Windows concerns.
- Access OLEDB/ACE providers are Windows concerns.

## Ports

Bind ASP.NET Core to `http://localhost:<port>` or `http://0.0.0.0:<port>` when needed. Prefer launch settings or `ASPNETCORE_URLS` over hardcoded URLs.
