# H3VR Modding Monorepo

A combined knowledge base and mod source repo for **Hot Dogs, Horseshoes & Hand Grenades (H3VR)**, with room set aside for **H3VR 2**.

```
.
├── docs/                    # Knowledge base (MkDocs → GitHub Pages)
│   ├── h3vr/                #   H3VR: setup, game API notes, tooling, publishing
│   └── h3vr2/               #   H3VR 2: placeholder until there is something to document
├── games/
│   ├── h3vr/
│   │   ├── Directory.Build.props   # shared build settings for every H3VR code mod
│   │   ├── mods/<ModName>/         # one folder per BepInEx code mod
│   │   └── unity/                  # MeatKit / Unity asset projects (Git LFS)
│   └── h3vr2/
├── tools/package.py         # builds Thunderstore-ready zips
├── Directory.Build.props    # repo-wide C# settings
└── .github/workflows/       # CI: build + package mods, deploy docs
```

## Quick start

1. Install the [.NET SDK](https://dotnet.microsoft.com/download) (8.0 or newer).
2. Build every mod:
   ```bash
   dotnet build games/h3vr/H3VR.Mods.sln -c Release
   ```
3. Package one for Thunderstore:
   ```bash
   python tools/package.py games/h3vr/mods/ExampleMod
   ```
   The zip ends up in `dist/`.
4. Browse the docs locally:
   ```bash
   pip install mkdocs-material && mkdocs serve
   ```

## Adding a new mod

Copy `games/h3vr/mods/ExampleMod`, rename the folder, the `.csproj` and the namespace, update `thunderstore/manifest.json`, then add it to the solution:

```bash
dotnet sln games/h3vr/H3VR.Mods.sln add games/h3vr/mods/MyMod/MyMod.csproj
```

See [docs/contributing.md](docs/contributing.md) for conventions.
