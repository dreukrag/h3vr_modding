using BepInEx;
using BepInEx.Configuration;
using BepInEx.Logging;
using HarmonyLib;
using UnityEngine.SceneManagement;

namespace ExampleMod
{
    [BepInPlugin(MyPluginInfo.PLUGIN_GUID, MyPluginInfo.PLUGIN_NAME, MyPluginInfo.PLUGIN_VERSION)]
    [BepInProcess("h3vr.exe")]
    public class Plugin : BaseUnityPlugin
    {
        internal static ManualLogSource Log;
        internal static ConfigEntry<bool> LogSceneChanges;

        private void Awake()
        {
            Log = Logger;
            LogSceneChanges = Config.Bind("General", "LogSceneChanges", true,
                "Write a line to the BepInEx log every time a scene loads.");

            new Harmony(MyPluginInfo.PLUGIN_GUID).PatchAll();
            SceneManager.sceneLoaded += OnSceneLoaded;

            Log.LogInfo($"{MyPluginInfo.PLUGIN_NAME} {MyPluginInfo.PLUGIN_VERSION} loaded");
        }

        private static void OnSceneLoaded(Scene scene, LoadSceneMode mode)
        {
            if (LogSceneChanges.Value)
                Log.LogInfo($"Scene loaded: {scene.name}");
        }
    }

    // Example Harmony patch. Before enabling, confirm the target type and method
    // exist in the current Assembly-CSharp.dll (open it in dnSpy or ILSpy).
    //
    // [HarmonyPatch(typeof(FistVR.FVRFireArm), "Awake")]
    // internal static class FireArmAwakePatch
    // {
    //     private static void Postfix(FistVR.FVRFireArm __instance)
    //     {
    //         Plugin.Log.LogDebug($"Firearm spawned: {__instance.name}");
    //     }
    // }
}
