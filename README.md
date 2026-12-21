# Napoleonic Rim

A RimWorld mod that brings the armies of the Napoleonic Wars to the Rim: five
national factions, their line infantry, light troops, officers and cavalry,
period muskets, rifles and swords, field cannons, uniforms and medals.

Napoleonic Rim is a continuation of the original **Napoleonic Age** mod. See
[Credits](#credits).

## Supported versions

| RimWorld | Status |
| --- | --- |
| 1.7 | Full feature set: bouncing round shot, siege cannons, built-in medals, coalition diplomacy |
| 1.6 | All factions and units. Medals need Rocket's Medals. Cavalry may arrive on foot and round shot doesn't bounce |
| 1.5 | France, Britain and Prussia |
| 1.4 | France, Britain and Prussia |
| 1.3 | France, Britain and Prussia |

`LoadFolders.xml` picks the right folder for your game version automatically.

## Requirements

Load these **before** Napoleonic Rim:

1. [Harmony](https://steamcommunity.com/sharedfiles/filedetails/?id=2009463077) ([GitHub](https://github.com/pardeike/HarmonyRimWorld/releases/latest))
2. [Vanilla Expanded Framework](https://steamcommunity.com/workshop/filedetails/?id=2023507013) ([GitHub](https://github.com/AndroidQuazar/VanillaExpandedFramework))
3. [Giddy-Up 2 - Continued](https://steamcommunity.com/sharedfiles/filedetails/?id=3674332861) ([GitHub](https://github.com/MemeGoddess/GiddyUp2)), for mounted cavalry

> **Important:** turn on *Disable texture caching* in
> *Options → Mod Settings → Vanilla Expanded Framework*, or uniforms may not
> display correctly.

Optional:

- **Royalty DLC**: the Empire becomes a permanent enemy of the Napoleonic factions.
- **Rocket's Medals** (1.6 only): needed for medals on 1.6. On 1.7 the medal
  system is built in and Rocket's Medals isn't needed.

## What the mod adds

### Factions

Each nation is a medieval-tech faction with its own culture, name pack,
traders and national religion.

| Faction | Religion | Versions |
| --- | --- | --- |
| French Regiment | Catholicism | 1.3+ |
| British Regiment | Anglicanism | 1.3+ |
| Prussian Regiment | Protestantism | 1.3+ |
| Austrian Regiment | Catholicism | 1.6+ |
| Russian Regiment | Orthodoxy | 1.6+ |

On new 1.7 worlds, Britain, Prussia, Austria and Russia start as enemies of
France. Napoleonic factions bring field cannons instead of mortars when they
besiege you (1.7).

### Troops

| Nation | Infantry | Officers | Cavalry |
| --- | --- | --- | --- |
| France | Line infantry, light infantry, line grenadiers | Line officer, grenadier officer, **Marshal** (faction leader) | Cuirassier trooper and officer, hussar, lancer |
| Britain | Line infantry, light infantry, riflemen | Infantry officer, colonel | Heavy dragoon, hussar |
| Prussia | Landwehr, line infantry | Colonel | Cuirassier |
| Austria | Line infantry | Officer, colonel | Cuirassier |
| Russia | Line infantry | Junior officer, officer, colonel | |

Cavalry always arrive on horseback, and infantry no longer ride animals on
walk-in raids (1.7).

### Weapons

- **Muskets and rifles:** Charleville musket, Charleville light musket, Brown
  Bess, Potsdam 1809 musket, Baker rifle, and the officer's pistol.
- **Swords and melee:** French infantry briquet, Prussian briquet, British
  rifle sword, French cavalry sabre, French XI cuirassier sword, British 1796
  heavy sword, officer sword, French cavalry lance, and the sapper axe (good
  at breaching walls).
- **Artillery:** a 6-pounder field cannon firing round shot (30 tiles; on 1.7
  it skips along the ground a few times before stopping) and canister (14
  tiles, sprays balls like a giant shotgun).

Weapons are medieval tech and are made at a fueled or electric smithy. Research them
through the *Napoleonic Era*, the national *Early Technology* projects and
*Napoleonic artillery*.

### Uniforms and clothing

Full uniforms, shakos, bicornes and cuirasses for every nation, including the
French Marshal's uniform and bicorne. Civilian clothes include a formal shirt,
waistcoat and top hat.

### Medals

Three French medals (Légion d'honneur Chevalier and Grand Cross, Order of the
Iron Crown) and three British medals (Egypt Medal, Waterloo Medal, Army Gold
Medal). Medals can't be damaged, burned or lost when a pawn is downed,
operated on or returns from a caravan.

## Translations

Simplified Chinese (简体中文) and Traditional Chinese (繁體中文) cover every
faction, troop, weapon, uniform, research project and medal on all supported
versions, plus the medal interface. Pawn names are transliterated into Chinese
characters too (让 拉纳 style), using the usual Chinese renderings of French,
British, German and Russian names. Traditional Chinese is converted from the
Simplified text. The translation source and generator live in
`Source/Translation`; edit `zh.py` and run `gen.py` to regenerate the files; names live in
`names/*.map` and are written by `gen_names.py`.

## Save compatibility

On 1.7, weapon and bullet def names start with `NW_`. Weapons in 1.7 saves
made before this change are lost, so start a new save or re-equip your pawns.

## Building the 1.7 assembly

The C# source for the bouncing round shot, the 1.7 patches and the medal
system is in `Source/NapoleonicRim`. With the .NET SDK installed:

```sh
cd Source/NapoleonicRim
dotnet build -c Release
```

The output goes to `1.7/Assemblies/NapoleonicRim.dll`.

## Credits

Napoleonic Rim builds on **Napoleonic Age**, the original mod by
[bean](https://steamcommunity.com/profiles/76561198082686611), later updated
by [Mlie](https://steamcommunity.com/id/Mlie) as part of his resurrected mods
([emipa606/NapoleonicAge](https://github.com/emipa606/NapoleonicAge)).

- **[33rd]King_George**: revived the mod and reworked the XML
- **[Rick G.](https://steamcommunity.com/profiles/76561198273245423)**: all the weapons
- **[Bradson](https://steamcommunity.com/profiles/76561198150614009)**: Oversized Apparel, commissioned for the mod, and much help along the way
- **[Immortalus](https://steamcommunity.com/profiles/76561198263538111/)**: Napoleon storyteller and mod page design
- **DanDMan68**: French, British and Prussian uniforms
- **[Lavakookie](https://steamcommunity.com/profiles/76561198028818624)**: French and Prussian map icons
- **Vali'yra Dragunova**: British map icon
- **Sir Van**: cannon texture
- **Rocket**: Rocket's Medals, whose medal system is built into the 1.7 version with permission
- **Morphium**: the hundreds of random names

## License

[MIT](LICENSE)
