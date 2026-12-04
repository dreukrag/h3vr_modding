# ExampleMod (developer notes)

- `Plugin.cs`: BepInEx entry point.
- `thunderstore/`: everything that ships in the Thunderstore zip besides the DLL (`manifest.json`, `README.md`, `icon.png`).
- Keep `version_number` in `manifest.json` and `<Version>` in the `.csproj` in sync. `tools/package.py` refuses to package if they differ.
