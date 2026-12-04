# Contributing

## Layout rules

- One folder per mod: `games/<game>/mods/<ModName>/`, with exactly one `.csproj` and a `thunderstore/` folder.
- Shared build settings go in `games/<game>/Directory.Build.props`, not in individual `.csproj` files.
- **Never commit game files** (`Assembly-CSharp.dll` and the like). Compile against the `H3VR.GameLibs` NuGet package.
- Unity/MeatKit projects go in `games/<game>/unity/` and use Git LFS.

## Docs

- Put knowledge base pages under `docs/<game>/` and add them to `nav` in `mkdocs.yml`.
- Game API pages state the game build they were checked against.
- Preview with `mkdocs serve`.

## Commits & versions

- Mods are versioned on their own. Tag releases as `<ModName>-v<version>`.
- Prefix commit messages with the area: `ExampleMod: ...`, `docs: ...`, `ci: ...`.
