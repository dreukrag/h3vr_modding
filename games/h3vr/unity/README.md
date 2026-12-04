# Unity / MeatKit projects

Asset mods (new guns, items, maps) are built from a Unity project with the community **MeatKit** toolkit rather than from a plain C# project.

Put each one in its own folder here, e.g. `games/h3vr/unity/MyGunPack/`.

- Run `git lfs install` before committing assets. `.gitattributes` already routes models, textures and audio through LFS.
- `Library/`, `Temp/`, `Logs/` and built bundles are gitignored.
- Use the exact Unity version MeatKit asks for. A different one will produce bundles the game can't load.
- If these projects get very large, consider moving them to their own repos and linking them from the docs. Unity projects make clones slow.
