# H3VR overview

H3VR is a Unity game. Mods come in two kinds:

| Kind | What it changes | Built with | Lives in |
| --- | --- | --- | --- |
| **Code mods** | Game logic: new behaviour, fixes, tweaks | C# + BepInEx + Harmony | `games/h3vr/mods/` |
| **Asset mods** | New items, guns, maps, sosigs | Unity + MeatKit, loaded by community loaders | `games/h3vr/unity/` |

Many real mods are both: a MeatKit asset bundle plus a small C# plugin for custom behaviour.

Start with [Getting started](getting-started.md).
