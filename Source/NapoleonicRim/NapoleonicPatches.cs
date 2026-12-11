using System.Collections.Generic;
using System.Reflection;
using HarmonyLib;
using RimWorld;
using UnityEngine;
using Verse;

namespace NapoleonicRim
{
    /// <summary>Put on a shell item def: while that shell is loaded, the gun's range becomes this value.</summary>
    public class ShellRangeExtension : DefModExtension
    {
        public float range = -1f;
    }

    /// <summary>Marks a Napoleonic faction.</summary>
    public class NapoleonicFactionExtension : DefModExtension
    {
        /// <summary>Turret this faction builds in sieges instead of mortars.</summary>
        public ThingDef siegeArtillery;

        /// <summary>True on France. New worlds start every Napoleonic faction hostile to France.</summary>
        public bool isFrance;
    }

    [HarmonyPatch(typeof(VerbProperties), nameof(VerbProperties.AdjustedRange))]
    public static class Patch_ShellRange
    {
        public static void Postfix(Verb ownerVerb, ref float __result)
        {
            var comp = ownerVerb?.EquipmentSource?.TryGetComp<CompChangeableProjectile>();
            var ext = comp?.LoadedShell?.GetModExtension<ShellRangeExtension>();
            if (ext != null && ext.range > 0f)
                __result = ext.range;
        }
    }

    [HarmonyPatch(typeof(Faction), nameof(Faction.TryMakeInitialRelationsWith))]
    public static class Patch_FranceEnemies
    {
        public static void Postfix(Faction __instance, Faction other)
        {
            if (__instance == null || other == null || __instance.IsPlayer || other.IsPlayer) return;
            var a = __instance.def.GetModExtension<NapoleonicFactionExtension>();
            var b = other.def.GetModExtension<NapoleonicFactionExtension>();
            if (a == null || b == null || a.isFrance == b.isFrance) return;

            SetHostile(__instance, other);
            SetHostile(other, __instance);
        }

        private static void SetHostile(Faction from, Faction to)
        {
            var rel = from.RelationWith(to, true);
            if (rel == null) return;
            rel.baseGoodwill = -100;
            rel.kind = FactionRelationKind.Hostile;
        }
    }

    [HarmonyPatch(typeof(SiegeBlueprintPlacer), "PlaceArtilleryBlueprints")]
    public static class Patch_SiegeCannons
    {
        private static readonly FieldInfo FactionField = AccessTools.Field(typeof(SiegeBlueprintPlacer), "faction");
        private static readonly MethodInfo FindArtySpot = AccessTools.Method(typeof(SiegeBlueprintPlacer), "FindArtySpot");
        private static readonly FieldInfo MaxArtyField = AccessTools.Field(typeof(SiegeBlueprintPlacer), "MaxArtyCount");

        public static bool Prefix(float points, Map map, ref IEnumerable<Blueprint_Build> __result)
        {
            var faction = FactionField?.GetValue(null) as Faction;
            var artyDef = faction?.def.GetModExtension<NapoleonicFactionExtension>()?.siegeArtillery;
            if (artyDef == null || FindArtySpot == null) return true;

            __result = PlaceCannons(points, map, faction, artyDef);
            return false;
        }

        private static IEnumerable<Blueprint_Build> PlaceCannons(float points, Map map, Faction faction, ThingDef artyDef)
        {
            var max = MaxArtyField != null ? (int)MaxArtyField.GetRawConstantValue() : 2;
            // Cannons are cheaper and shorter-ranged than mortars, so a siege brings one more of them.
            var count = Mathf.Clamp(Mathf.RoundToInt(points / SiegeBlueprintPlacer.ArtyCost), 1, max + 1);
            for (var i = 0; i < count; i++)
            {
                var rot = Rot4.Random;
                var spot = (IntVec3)FindArtySpot.Invoke(null, new object[] { artyDef, rot, map });
                if (!spot.IsValid) yield break;
                yield return GenConstruct.PlaceBlueprintForBuild(artyDef, spot, map, rot, faction, null, null, null, true);
            }
        }
    }
}
