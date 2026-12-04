# Game API notes (H3VR)

> Last checked against: **H3VR.GameLibs 1.120.26** (type names and base classes in the table below)

These notes describe the game's own code in `Assembly-CSharp.dll`. It is not a stable API, so it can change with any update. Confirm names in a decompiler before relying on them.

## Namespaces

| Namespace | Contents |
| --- | --- |
| `FistVR` | Nearly all gameplay code |

## Core types

These are the starting points most mods touch. Add a section per type as you learn more.

| Type | What it is |
| --- | --- |
| `FVRInteractiveObject` | Base for anything a hand can interact with |
| `FVRPhysicalObject` | Base for grabbable physical items (subclass of `FVRInteractiveObject`) |
| `FVRFireArm` | Base for firearms |
| `FVRViveHand` | The player's hand: input and what it's holding |
| `GM` | Global game manager singleton (player, options, current scene state) |
| `IM` | Item manager: the object database (`IM.OD` maps object IDs to `FVRObject` entries) |
| `FVRObject` | Item definition (ID, category, prefab reference) |
| `Sosig` | NPC enemies/allies |
| `TNH_Manager` | Take & Hold game mode controller |

## Patterns

### Harmony patch template

```csharp
[HarmonyPatch(typeof(FistVR.SomeType), nameof(FistVR.SomeType.SomeMethod))]
internal static class SomeTypeSomeMethodPatch
{
    private static void Postfix(FistVR.SomeType __instance)
    {
        // runs after the original method
    }
}
```

Use `nameof(...)` where the member is public so a rename breaks the build instead of failing silently at runtime.

## Template for a new entry

```markdown
### `TypeName.Member`
- **Kind:** method / field / property
- **Signature:** `...`
- **Notes:** what it does, when it's called
- **Checked:** game build X
```
