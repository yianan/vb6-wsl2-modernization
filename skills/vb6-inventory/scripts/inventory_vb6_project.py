#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

SOURCE_EXTS = {".vbp", ".vbg", ".frm", ".bas", ".cls", ".ctl"}
DATA_EXTS = {".mdb", ".accdb", ".db", ".sqlite", ".sqlite3"}
RESOURCE_EXTS = {".frx", ".res", ".ico", ".bmp", ".jpg", ".jpeg", ".png"}

PROC_RE = re.compile(r"^\s*(Public|Private|Friend)?\s*(Sub|Function|Property)\s+([A-Za-z_][A-Za-z0-9_]*)", re.I)
CONTROL_RE = re.compile(r"^\s*Begin\s+([A-Za-z0-9_.]+)\s+([A-Za-z_][A-Za-z0-9_]*)", re.I)
VBP_ENTRY_RE = re.compile(r"^(Form|Module|Class|UserControl|PropertyPage|RelatedDoc|Resource32)=(.+)$", re.I)
VBP_DEP_RE = re.compile(r"^(Object|Reference)=(.+)$", re.I)

DATA_PATTERNS = [
    "OpenDatabase",
    "CreateDatabase",
    "OpenRecordset",
    "CreateQueryDef",
    "ADODB.",
    "DAO.",
    "Recordset",
    "QueryDef",
    "Provider=",
    "ConnectionString",
]

RISK_PATTERNS = [
    "Declare Function",
    "Declare Sub",
    "CreateObject",
    "GetObject",
    "WithEvents",
    "On Error Resume Next",
    "On Error GoTo",
    "Resume Next",
    "Err.Number",
    "Err.Description",
    "Option Base",
    "Option Explicit",
    "LBound",
    "UBound",
    "ReDim Preserve",
    "ReDim",
    "Collection",
    "Variant",
    "App.Path",
]


def read_text(path: Path) -> str:
    for encoding in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(errors="ignore")


def parse_vbp(path: Path) -> dict:
    entries = []
    dependencies = []
    metadata = {}
    for line in read_text(path).splitlines():
        line = line.strip()
        m_entry = VBP_ENTRY_RE.match(line)
        if m_entry:
            entries.append({"kind": m_entry.group(1), "value": m_entry.group(2)})
            continue
        m_dep = VBP_DEP_RE.match(line)
        if m_dep:
            dependencies.append({"kind": m_dep.group(1), "value": m_dep.group(2)})
            continue
        if "=" in line:
            key, value = line.split("=", 1)
            if key in {"Startup", "Name", "Title", "ExeName32", "Command32"}:
                metadata[key] = value.strip().strip('"')
    return {"path": str(path), "entries": entries, "dependencies": dependencies, "metadata": metadata}


def scan_source(path: Path) -> dict:
    text = read_text(path)
    procedures = []
    controls = []
    data_hits = []
    risk_hits = []
    for number, line in enumerate(text.splitlines(), 1):
        proc = PROC_RE.match(line)
        if proc:
            procedures.append({"line": number, "kind": proc.group(2), "name": proc.group(3)})
        control = CONTROL_RE.match(line)
        if control:
            controls.append({"line": number, "type": control.group(1), "name": control.group(2)})
        for pattern in DATA_PATTERNS:
            if pattern.lower() in line.lower():
                data_hits.append({"line": number, "pattern": pattern})
        for pattern in RISK_PATTERNS:
            if pattern.lower() in line.lower():
                risk_hits.append({"line": number, "pattern": pattern})
    return {
        "path": str(path),
        "lines": text.count("\n") + 1 if text else 0,
        "procedures": procedures,
        "controls": controls,
        "data_hits": data_hits,
        "risk_hits": risk_hits,
    }


def inventory(root: Path) -> dict:
    files = [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts]
    vb_files = [p for p in files if p.suffix.lower() in SOURCE_EXTS]
    data_files = [p for p in files if p.suffix.lower() in DATA_EXTS]
    resource_files = [p for p in files if p.suffix.lower() in RESOURCE_EXTS]
    binaries = [p for p in files if p.suffix.lower() in {".exe", ".dll", ".ocx"}]

    projects = [parse_vbp(p) for p in vb_files if p.suffix.lower() == ".vbp"]
    sources = [scan_source(p) for p in vb_files if p.suffix.lower() in {".frm", ".bas", ".cls", ".ctl"}]

    return {
        "root": str(root),
        "counts": {
            "source_files": len(vb_files),
            "projects": len(projects),
            "forms": sum(1 for p in vb_files if p.suffix.lower() == ".frm"),
            "modules": sum(1 for p in vb_files if p.suffix.lower() == ".bas"),
            "classes": sum(1 for p in vb_files if p.suffix.lower() == ".cls"),
            "data_files": len(data_files),
            "resources": len(resource_files),
            "binaries": len(binaries),
            "procedures": sum(len(s["procedures"]) for s in sources),
            "controls": sum(len(s["controls"]) for s in sources),
        },
        "projects": projects,
        "data_files": [str(p) for p in data_files],
        "resource_files": [str(p) for p in resource_files],
        "binaries": [str(p) for p in binaries],
        "sources": sources,
    }


def print_markdown(data: dict) -> None:
    print(f"# VB6 Inventory\n")
    print(f"Root: `{data['root']}`\n")
    print("## Counts")
    for key, value in data["counts"].items():
        print(f"- {key}: {value}")
    print("\n## Projects")
    for project in data["projects"]:
        meta = project["metadata"]
        name = meta.get("Name") or meta.get("Title") or Path(project["path"]).name
        print(f"- `{project['path']}`: {name}")
        if meta:
            for key, value in meta.items():
                print(f"  - {key}: {value}")
        print(f"  - entries: {len(project['entries'])}")
        print(f"  - dependencies: {len(project['dependencies'])}")
    print("\n## Data Files")
    for path in data["data_files"]:
        print(f"- `{path}`")
    print("\n## Source Highlights")
    for source in data["sources"]:
        if source["procedures"] or source["controls"] or source["data_hits"] or source["risk_hits"]:
            print(f"- `{source['path']}`: {source['lines']} lines, {len(source['procedures'])} procedures, {len(source['controls'])} controls, {len(source['data_hits'])} data hits, {len(source['risk_hits'])} risk hits")


def main() -> None:
    parser = argparse.ArgumentParser(description="Inventory a classic VB6 project.")
    parser.add_argument("path", help="Project root or VB6 source folder")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of Markdown")
    args = parser.parse_args()

    data = inventory(Path(args.path).resolve())
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print_markdown(data)


if __name__ == "__main__":
    main()
