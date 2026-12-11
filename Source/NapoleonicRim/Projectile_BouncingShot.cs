using RimWorld;
using UnityEngine;
using Verse;

namespace NapoleonicRim
{
    /// <summary>
    /// Settings for a bouncing cannonball, read from the projectile ThingDef:
    /// &lt;modExtensions&gt;&lt;li Class="NapoleonicRim.BouncingShotExtension"&gt;...&lt;/li&gt;&lt;/modExtensions&gt;
    /// </summary>
    public class BouncingShotExtension : DefModExtension
    {
        /// <summary>How many times the ball skips after its first landing.</summary>
        public int bounces = 3;
        /// <summary>Each skip travels this fraction of the previous leg's length.</summary>
        public float distanceFactor = 0.5f;
        /// <summary>Each skip does this fraction of the previous leg's damage.</summary>
        public float damageFactor = 0.7f;
        /// <summary>A skip shorter than this many cells ends the ball instead.</summary>
        public float minDistance = 2f;
    }

    /// <summary>
    /// Solid round shot. When it lands, or hits a pawn or low obstacle, it deals its damage and then
    /// skips on along the same line, a shorter distance and with less force each time, until it runs out
    /// of bounces or hits something solid such as a wall.
    /// </summary>
    public class Projectile_BouncingShot : Bullet
    {
        private int bouncesLeft = -1;
        private float damageMultiplier = 1f;

        private BouncingShotExtension Props => def.GetModExtension<BouncingShotExtension>() ?? DefaultProps;
        private static readonly BouncingShotExtension DefaultProps = new BouncingShotExtension();

        public override int DamageAmount => Mathf.Max(1, Mathf.RoundToInt(base.DamageAmount * damageMultiplier));

        protected override void Impact(Thing hitThing, bool blockedByShield = false)
        {
            Map map = Map;
            Vector3 impactPos = ExactPosition;

            if (bouncesLeft < 0)
                bouncesLeft = Props.bounces;

            bool stoppedBySolid = blockedByShield
                || (hitThing is Building building && building.def.Fillage == FillCategory.Full);

            if (map != null && !stoppedBySolid && bouncesLeft > 0)
                TryBounce(map, impactPos);

            if (map != null)
                FleckMaker.ThrowDustPuff(impactPos, map, 1.2f);

            base.Impact(hitThing, blockedByShield);
        }

        private void TryBounce(Map map, Vector3 from)
        {
            Vector3 travelled = from - origin;
            travelled.y = 0f;
            float lastLeg = travelled.magnitude;
            float nextLeg = lastLeg * Props.distanceFactor;
            if (nextLeg < Props.minDistance)
                return;

            Vector3 dir = travelled.normalized;
            IntVec3 destCell = (from + dir * nextLeg).ToIntVec3();
            if (!destCell.InBounds(map) || destCell == from.ToIntVec3())
                return;

            var next = (Projectile_BouncingShot)ThingMaker.MakeThing(def);
            next.bouncesLeft = bouncesLeft - 1;
            next.damageMultiplier = damageMultiplier * Props.damageFactor;
            GenSpawn.Spawn(next, from.ToIntVec3(), map);
            next.Launch(launcher, from, destCell, destCell, ProjectileHitFlags.All, false, equipment);
        }

        public override void ExposeData()
        {
            base.ExposeData();
            Scribe_Values.Look(ref bouncesLeft, "bouncesLeft", -1);
            Scribe_Values.Look(ref damageMultiplier, "damageMultiplier", 1f);
        }
    }
}
