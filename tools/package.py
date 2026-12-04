#!/usr/bin/env python3
"""Build a Thunderstore zip for one mod.

Usage: python tools/package.py games/h3vr/mods/ExampleMod [--config Release]

Expects the mod to be built already (dotnet build -c Release). The zip contains:
  manifest.json, README.md, icon.png  (from <mod>/thunderstore/)
  <AssemblyName>.dll                  (from <mod>/bin/<config>/)
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def csproj_value(csproj: Path, tag: str) -> str | None:
    m = re.search(rf"<{tag}>([^<]+)</{tag}>", csproj.read_text(encoding="utf-8"))
    return m.group(1).strip() if m else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mod_dir", type=Path)
    ap.add_argument("--config", default="Release")
    ap.add_argument("--out", type=Path, default=REPO / "dist")
    args = ap.parse_args()

    mod = args.mod_dir.resolve()
    ts = mod / "thunderstore"
    csprojs = list(mod.glob("*.csproj"))
    if len(csprojs) != 1:
        fail(f"expected exactly one .csproj in {mod}")
    csproj = csprojs[0]

    manifest = json.loads((ts / "manifest.json").read_text(encoding="utf-8"))
    for key in ("name", "version_number", "website_url", "description", "dependencies"):
        if key not in manifest:
            fail(f"manifest.json is missing '{key}'")
    if not re.fullmatch(r"[A-Za-z0-9_]+", manifest["name"]):
        fail("manifest name may only contain letters, digits and underscores")
    if len(manifest["description"]) > 250:
        fail("manifest description must be 250 characters or fewer")

    version = csproj_value(csproj, "Version")
    if version and version != manifest["version_number"]:
        fail(f"version mismatch: {csproj.name} has {version}, manifest.json has {manifest['version_number']}")

    assembly = csproj_value(csproj, "AssemblyName") or csproj.stem
    dll = mod / "bin" / args.config / f"{assembly}.dll"
    if not dll.exists():
        fail(f"{dll} not found; run: dotnet build {csproj} -c {args.config}")

    files = {
        "manifest.json": ts / "manifest.json",
        "README.md": ts / "README.md",
        "icon.png": ts / "icon.png",
        dll.name: dll,
    }
    for arc, path in files.items():
        if not path.exists():
            fail(f"missing {path} (Thunderstore requires {arc})")
    # Ship a CHANGELOG.md too if the mod has one.
    if (ts / "CHANGELOG.md").exists():
        files["CHANGELOG.md"] = ts / "CHANGELOG.md"

    args.out.mkdir(parents=True, exist_ok=True)
    zip_path = args.out / f"{manifest['name']}-{manifest['version_number']}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for arc, path in files.items():
            z.write(path, arc)
    print(zip_path)


if __name__ == "__main__":
    main()
