# Medals (1.7)

This folder is a standalone port of **Rocket's Medals** by Rocket
(https://github.com/rocket2guns/RocketsMedals, Steam workshop 3692393053), built into
NapoleonicRim for RimWorld 1.7 so it does not need Rocket's mod.

Rocket's licence, quoted from the mod page:

> I have included the source code, PSDs, and everything in the mod itself as well as on my github.
> Anyone is free to use it for anything, and if I fail to keep this maintained it is just fine to take
> over it and maintain it.

Changes from the original:
- Namespace `MedalMod` -> `NapoleonicRim.Medals`, def and translation prefix `ROCKET_` -> `NW_`,
  Harmony id `com.napoleonicrim.medals`, UI textures under `Textures/UI/NWMedals`, so it can run
  alongside Rocket's own mod without clashing.
- Compiled against the RimWorld 1.7 reference assemblies (net10.0).
- Rocket's bundled sci-fi medals and their Royalty-gated recipes are left out; the mod ships
  French and British Napoleonic medals instead (`1.7/Defs/Medals/Medals_Napoleon.xml`).

On 1.6 the medals still use Rocket's mod when it is installed (`Mods/RocketsMedals`).
