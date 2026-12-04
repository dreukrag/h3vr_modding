# Publishing (H3VR)

Mods are distributed on [Thunderstore](https://thunderstore.io/c/h3vr/).

## Package contents

Each mod's `thunderstore/` folder holds:

| File | Rules |
| --- | --- |
| `manifest.json` | `name` (letters, digits, `_`), `version_number` (semver), `website_url`, `description` (≤ 250 chars), `dependencies` |
| `README.md` | Shown on the Thunderstore page |
| `icon.png` | Exactly 256×256 |
| `CHANGELOG.md` | Optional |

Dependency strings use the form `Author-Package-1.2.3`. Look up the current version of each dependency on Thunderstore, especially `BepInEx-BepInExPack_H3VR`.

## Release steps

1. Bump `<Version>` in the `.csproj` and `version_number` in `manifest.json` (they must match).
2. Update the changelog.
3. Build and package:
   ```bash
   dotnet build games/h3vr/H3VR.Mods.sln -c Release
   python tools/package.py games/h3vr/mods/MyMod
   ```
4. Install `dist/MyMod-x.y.z.zip` into a clean r2modman profile with "Import local mod" and test it.
5. Upload on Thunderstore. CI also uploads each mod's zip as a build artifact.
6. Tag the commit: `git tag MyMod-v1.2.3`.
