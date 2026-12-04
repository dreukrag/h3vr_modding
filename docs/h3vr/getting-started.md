# Getting started (H3VR)

## 1. Set up a mod manager profile

1. Install **r2modman** (or the Thunderstore app) and pick H3VR.
2. Make a profile called `Dev`.
3. Install **BepInExPack_H3VR** into it. Launch the game once so BepInEx creates its folders.
4. Turn on the BepInEx console: in `BepInEx/config/BepInEx.cfg`, set `[Logging.Console] Enabled = true`.

## 2. Tools

- [.NET SDK 8+](https://dotnet.microsoft.com/download)
- An IDE: Visual Studio, Rider, or VS Code with the C# extension
- A decompiler for reading game code: **dnSpyEx** or **ILSpy**
- Optional: **UnityExplorer** (from Thunderstore) for browsing the live scene in game

## 3. Build the example mod

```bash
dotnet build games/h3vr/H3VR.Mods.sln -c Release
```

To have builds copied straight into your profile, copy `games/h3vr/H3VR.local.props.example` to `H3VR.local.props` and set `H3VRPluginsDir` to the profile's `BepInEx/plugins` folder.

## 4. Check it loaded

Start the game through r2modman. The BepInEx console should show:

```
[Info   :Example Mod] Example Mod 0.1.0 loaded
```

## 5. Read the game's code

Open `h3vr_Data/Managed/Assembly-CSharp.dll` in dnSpyEx/ILSpy. Most game code is in the `FistVR` namespace. Record what you learn in [Game API notes](game-api.md).
