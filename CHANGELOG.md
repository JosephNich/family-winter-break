# Changelog

Every change to the pack is listed here, newest first.

## v0.2.2 (2026-12-20): Productive Bees, longer ropes

### Added
- **Productive Bees** 13.13.0 from Modrinth, pinned.
  - Installing it switches off two of ProductiveLib's upgrade recipes (ProductiveLib comes inside Productive Farming and Productive Bees): Upgrade Base from a honeycomb and Upgrade: Time II from honey blocks. The datapack `moonlight-global-datapacks/fwb-productivelib-classic-upgrades` adds both back, so no existing recipe is lost. Productive Bees' own versions work too.
  - `config/productivebees-server.toml`: `treeGrowNestChance = 0.0` (was 0.02). With the default, growing one sapling near flowers could give every later tree of that kind a Productive Bees nest until the server restarted. Vanilla bee nests on grown trees are unchanged.
  - Known and accepted: its machines (centrifuges, bottler and others) duplicate their contents when they're built into an airship, and bees that fly out of a hive on an airship don't come back. Some bees change blocks around them, for example cobblestone into lava. Honeycomb blocks weigh 4 times as much on airships, because Productive Bees adds them to a storage-block tag that Sable treats as extra heavy. Create contraptions probably can't move Productive Bees' advanced hives, because the mod marks them as not movable.

### Fixes
- **Create rope pulleys:** the limit is 1,088 blocks instead of 384 (`config/create-server.toml`). That's the full height of the world, so a rope can reach from the tallest peaks down to the valleys.
- **Airship physics:** Sable now works out ship movement in 4 steps per tick instead of 2 (`config/sable-server.toml`). In tests, 37 of 48 falling test platforms landed on top of the ground, against 21 of 48 before; the rest sank into it, and at the old setting a few fell out of the world. In a smaller follow-up test of drops from high up, all 16 landed on top at the new setting and none did at the old one. It costs at most about 1 ms more per tick during a mass landing (about 0.1 ms on average), well within the server's budget.
- **Spark tip corrected:** the v0.2.0 notes said `/spark profiler` still works. Without a flag, `/spark profiler start` uses the same profiler that crashes Java on Apple-silicon Macs, so use `/spark profiler start --force-java-sampler`.

### Server
- The playtest world was started over with this update, so bee nests generate around spawn. The 0.2.1 world is kept as `playtest-0.2.1-2026-12-20`.
- The world now uses seed `2592451844589050534`, which the owner picked because the old seed's spawn was next to the ocean. The game's own spawn (0, 196, 0) is kept, so there's no `/setworldspawn` step any more. Chunky and the far-view generation are centered on 0, 0.
- The server is restarted right after publishing, because a game on 0.2.2 can hit errors, and may crash, on a server still on 0.2.1.

## v0.2.1 (2026-12-19): Aeronautics Discovery removed

### Removed
- **Create Aeronautics Discovery** and its config file. It froze the server: when one of its wrecks or balloons generated, it loaded the chunks around it on the server's main thread to turn it into a ship, and the server waited for them to finish generating. On the taller terrain that took over a minute, and Minecraft's watchdog shut the server down. Its wrecks, loot balloons, pillager airships and sky trader are gone. Create Aeronautics itself is unchanged.

### Server
- The playtest world was started over on the same seed and spawn, so none of the removed mod's wrecks are left behind. Nobody had played on it yet. The old copy is kept as `playtest-0.2.0-2026-12-19`.
- `server.properties` now has `max-tick-time=180000`: Minecraft waits 3 minutes instead of 1 before shutting down a server that seems stuck.

## v0.2.0 (2026-12-19): grand terrain and a new world

### Terrain
- Tectonic now uses taller settings in `config/tectonic.json`: height limit y1024 (was y640), vertical scale 3.25 (was 1.5), wider continents, gentler erosion, and islands off. On test worlds, mountain ranges topped out around y540–600 (they were about y340), half the ground in mountain areas sat above about y350 (it was about y200), and slopes were gentler.
- **Existing worlds change too.** Tectonic's height and terrain settings apply to any world opened with this version: the world grows taller, and chunks generated from then on use the new terrain. Start a new world rather than opening one made before 0.2.0, single-player worlds included.
- The server starts a new world on seed `1528712900291385439`, with the spawn moved to a mainland plateau at 3128, 339, 1160. The 0.1.x world is kept as a backup and won't be opened again.

### Fixes
- **Rockets crashed the server on reaching space, in 0.1.x worlds too.** Cosmonautics copies a ship's chunk sections into space by their index, but space and the Moon were only 384 blocks tall, so a ship coming from the taller Overworld didn't fit. The server crashed, and crashed again on every restart. A datapack, `moonlight-global-datapacks/fwb-space-height-1088`, makes both 1088 blocks tall like the Overworld. In tests, a 100-block ship went to deep space, to the Moon and back with no errors, and a world stuck crashing started cleanly once the pack was added.
- **Spark's background profiler is off** (`config/spark/config.json`). It crashes Java on Apple-silicon Macs (a known async-profiler bug). `/spark profiler` still works when you ask for it.

### Airships
- A datapack, `moonlight-global-datapacks/fwb-airship-atmosphere`, makes the air thin more slowly with height. A balloon needs about the same lift to clear the new y600 peaks as it did for the old y340 ones. Wings and fins get a little more force at every height above sea level.

### Far view
- Distant Horizons: the server now generates far terrain out to 512 chunks for anyone who asks (it was 256); the default player distance stays 256. Fog starts later (`farFogStart` 0.5, `farFogDensity` 2.0), so the view is clear to about 2 km by default and about 4 km at 512. Because this file changed, your in-game Distant Horizons settings reset once.

### Web map
- BlueMap reads the real world height from `config/bluemap/packs/fwb-overworld-height`. Before, it hid deep ocean floors on the taller world.

### Dropped from the plan
- Turning off Lithium's raycast code wouldn't fix Pantographs & Wires' easier clicking after all: Sable, the physics engine behind Aeronautics, replaces the same code with higher priority, and its version is what lets players click blocks on ships.

## v0.1.6 (2026-12-19): far terrain stays on for Macs

### Fixes
- **Distant Horizons' far terrain switched itself off on Macs** a second after joining a world, every launch, with "Renderer disabled to try preventing GL state corruption" in chat. Its "generic rendering" (far-away clouds and beacon beams) isn't supported on Macs and threw an error that turned off all of its drawing. The pack now turns generic rendering off (`enableGenericRendering`, `enableCloudRendering` and `enableBeaconRendering = false` in `config/DistantHorizons.toml`), so far terrain stays on. Windows players lose only far-away beacon beams; The Weather Update already turned Distant Horizons' own clouds off.

## v0.1.5 (2026-12-19): crash fix and storm clouds

### Fixes
- **Server crash on right-click:** the playtest server crashed the first time a player right-clicked a block. Carry On + Create Aeronautics Compat 1.1.1 patches a distance check inside Carry On, and Carry On 2.2.6 took that check out (it now includes the add-on's fix itself). Carry On is now pinned to 2.2.5, the newest version the add-on works with. The add-on stays, because it also stops Carry On from picking up airship parts such as propellers, winches and sails. Unpin Carry On once the add-on is updated.
- **Storm clouds:** Distant Horizons no longer changes Minecraft's graphics settings (`overrideVanillaGraphicsSettings = false` in `config/DistantHorizons.toml`). It used to switch clouds off when it started, which hid The Weather Update's storms. The Weather Update now draws the cloud layer out to the Distant Horizons view distance. **If you launched the pack before this update, turn Clouds back on once:** Options → Video Settings → Clouds → Fancy.

### Server notes
- The README's server steps now set `allow-flight=true` in `server.properties`, so Minecraft's anti-flying check can't kick players during modded movement. This changes no pack files.

## v0.1.4 (2026-12-19): thruster tip

### Quest book
- **Jet Power** (Off the Ground) now says that thin air doesn't weaken Thrusters, so they keep pushing high above the mountains, where balloons and propellers fade. A check of the mods' code confirmed that Create Propulsion thrusters, rocket engines and Levitite don't depend on air pressure, while balloons, propellers, sails and fans lose lift and thrust in step with it.

## v0.1.3 (2026-12-19): taller mountains

### Terrain
- Tectonic's **elevation boost** is now 0.5 (`global_terrain.elevation_boost` in `config/tectonic.json`; vertical scale stays 1.5). It raises mountains and peaks but not lowlands. On a test seed, the tallest peak went from y287 to y338, while ground below y100 rose only 0.3 blocks on average.
- Mountain slopes are a little steeper: 72% of mountain ground can be walked without climbing, down from 77%. Generation speed is unchanged.
- Only new worlds get the new terrain.

### Server notes
- The README now gives pre-generation times measured on the test Mac.

## v0.1.2 (2026-12-19): quest book fact-check

### Quest book

A second fact-check compared every chapter with the mods' own files and made 57 fixes to 43 quests, in all 13 chapters. The main changes:

- **Welcome:** break a Grave to get your things back (whoever breaks it gets them), make one team for the whole family, teammates can build on each other's claims and where to change that, and click **Sleep** in bed to count for the night skip.
- **Getting Rolling:** rivers, lakes and the sea don't turn a Water Wheel; how many Large Cogwheels the Mixer and the farm need.
- **Off the Ground:** thruster exhaust sets people on fire; a Solid Fuel Thruster burns each item to the end; Pillager airplanes.
- **Lighter Than Air** (Off the Ground) now explains that air gets thinner as you climb, so lift weakens and a ship levels off. In this pack's taller world, that means building a bigger balloon or flying around the tallest mountains.
- **Beneath the Waves:** tiller controls, switching the Electrolyzer on, how much oxygen a sub uses, Guardians.
- **Strike Oil:** the full Aluminum Sheet setup, which fuels burn, the Diesel Engine's redstone throttle, and which towers make Kerosene. The final quest now uses Blaze Burners fed by a Mechanical Arm, because a Firebox burns more LPG than the tower makes. Its first two quests pay 64 spurs instead of 16.
- **Splitting the Atom:** how far a meltdown reaches, making the I/O blocks, picking up misplaced parts with a Wrench, where the Reactor Alarm goes.
- **Write the Code:** the Python bridge needs no server change; where a Turtle's tunnel digs.
- **To the Moon:** how far rocket exhaust reaches and how to test-fire safely; oil comes from Oil Rock.
- **The Farmhouse:** crop seasons, the Mixer's recipe filter, Fishing Journal pages.
- **The Arcane:** moving items in and out of the Ember Bore, where the Ember Emitter goes, plain Stone for the Natural Altar.
- **Hearth and Home:** founding a colony and letting the family build in it, hanging a cloth between Rope and Nails.
- **Winter Break:** finding snow while the world is in spring, Snowflake Lights instead of plain Fairy Lights, a checkbox for the photo by the tree, sleeping bags.
- **The Creative Workshop:** every Buried Treasure chest has a Heart of the Sea; keeping the press from making blocks.
- Three quests were all called "Say Cheese!". They are now "Cheese, Please!" (The Farmhouse), "Picture Perfect" (Hearth and Home) and "Say Cheese!" (Winter Break).
- The whole book now pays about 255 cogs.

## v0.1.1 (2026-12-19): Bountiful Fares cut

### Cut

- **Bountiful Fares** and its library **NexusLib**. Its mistletoe and its wild elderberry and passion fruit vines make world generation wait on the main server thread. In a test, pre-generating the map slowed from about 46 chunks a second to almost nothing, and the server couldn't shut down until it was force-stopped. No setting turns these off, and version 3.0.13 has the same vine bug.
- Cookies use the vanilla recipe again. Bountiful Fares made them need flour.

### Quest book

- **Fruit Hunter** (The Farmhouse) now asks for vanilla fruit: sweet berries, glow berries and a melon slice.

### Platform

- 136 files.

## v0.1.0 (2026-12-19): first test build

### Platform

- Minecraft 1.21.1, NeoForge 21.1.268, Java 21.
- 138 files from Modrinth and CurseForge: the mods in the design doc plus the libraries they need. Mods come from Modrinth when they're published there. CurseForge is used only for mods that aren't, and every one of those allows third-party downloads.

### Added beyond the original mod list

- **Vehicles and building:** Create: Interiors, Carry On with its Aeronautics compat, Create: Design n' Decor with its Aeronautics compat, Macaw's Roofs, Windows and Bridges, and Create: Tweaked Controllers.
- **Exploring and comfort:** Nature's Compass, Explorer's Compass, Create Ore Excavation, Chalk, TrashSlot, and Clumps.
- **Food and kitchen:** Brewin' and Chewin', Cooking for Blockheads, and Farmer's Respite (unofficial 1.21.1 port). Farmer's Respite replaces Brewin' and Chewin's kombucha recipe with its own.

### Cut

- **Immersive Animals:** no Minecraft 1.21.1 NeoForge build exists.
- **Snow Real Magic × Serene Seasons:** its CurseForge file blocks third-party downloads. Snow! Real Magic already has Serene Seasons support built in.
- **Create: Radionautics:** it turns CC: Tweaked's wireless modem recipes into radio antennas, which breaks the pack's rule of never changing existing recipes.
- **Create: The Factory Must Grow (original):** replaced by its Community Edition, which Chemica requires.
- **Construction Wand (original):** no 1.21.1 build. Replaced by the KOTS fork, which also works on airships.

### Swapped

- **Create: Steam 'n' Rails** uses an unofficial 1.21.1 port.
- **Create Cosmonautics** is the 26.12.310 full release from Modrinth.
- **Fairy Lights** is the Modrinth upload by Rafacasari, which is the same file as Fairy Lights Reborn on CurseForge.

### Pinned versions

- **Sodium 0.8.13:** 0.8.14 and newer refuse the Veil library version that Sable 2.0.6 bundles. If 0.8.13 causes trouble, the fallback is Sodium 0.8.15 plus Veil 4.5.3.
- **Create 6.0.10, Create: Pantographs and Wires, TFMG Community Edition 1.3.3a:** most add-ons require these exact versions.
- **Terralith 2.6.2:** without the pin, packwiz picks an older build.

### Client and server

- Client only: Sodium, ImmediatelyFast, Sound Physics Remastered, Mouse Tweaks, Controlling (and its library Searchables), and Ambient FX.
- Server only: BlueMap.
- Everything else installs on both, so single-player test worlds run the full pack.
- Lodestone, Malum's library, now comes from Modrinth (`lodestonelib`, the same file). The Weather Update still comes from CurseForge, because its Modrinth copy is unlisted and was never approved.

### Quest book

- 13 chapters with 187 optional quests that follow the design doc's outline, from first steps to the creative workshop. Every quest pays Numismatics coins, about 254 cogs across the whole book.
- Every item, block and dimension in the book was checked on the test server, and FTB Quests loads the book and saves it back unchanged.
- The chapter sources and build scripts are in `tools/quests/`.

### Settings

All changed config files are in `config/`, so the server and every PC get the same ones.

- **Terrain (Tectonic):** height limit y640, `vertical_scale` 1.5 (default 1.125), `erosion_scale` 0.2 (default 0.25). New worlds only.
- **Seasons (Serene Seasons):** the world starts in early spring, and seasons only move while someone is online. That way pre-generating the map or leaving the server running overnight doesn't use up the growing season.
- **Winter Time (Snowy Spirit):** follows the real calendar, Dec 20 to Jan 30, by the server PC's date.
- **Sleeping (Sleeping Overhaul):** the night now skips at once instead of fast-forwarding. On a server with Comforts, the fast-forward never ends: Comforts replaces the daytime sleep message that Sleeping Overhaul uses to stop it, so the server would keep racing and nobody could move. Bed rest stays on, so players click **Sleep** in bed to count toward skipping the night.
- **MineColonies:** colony raids are off. Raider camps and ships still appear in the world.
- **Aeronautics Discovery:** crashing or shot planes and balloons no longer explode. Pillager pilots still shoot fireworks, which hurt but break no blocks.
- **Village Bounties:** bounties pay Numismatics coins: easy about 1–2 bevels, medium 1–3 sprockets, hard about 3–5 sprockets, elite 2–4 cogs (elite also still gives an enchanted tool).
- **Embers:** ore generation stays on Auto, its default. In this pack that means Embers adds no ore of its own: lead comes from TFMG and Create Nuclear, and silver from Chemica's deepslate silver ore.
- **Claims (Open Parties and Claims):** uses FTB Teams as its party system, so the quest team and the claims party are the same.
- **Distant Horizons:** the server generates far terrain for everyone, out to 4,096 blocks around each player. Update prompts are off, so nobody updates it outside the pack. Each PC picks its own thread count.
- **Backups (Simple Backups):** every 2 hours while someone is online, keeping up to 10, and at most 25 GB per world.
- **BlueMap:** allowed to download the Minecraft files it needs to draw the map. The map is at port 8100 on the home network only.
- **Computers (CC: Tweaked):** in-game computers may reach port 8000 on the owner's PC (`192.168.0.107`) and on the server PC itself, for the Python bridge. Every other home-network address stays blocked.

### Known issues from the server test

The test server starts cleanly in about 30 seconds. These log errors don't affect play:

- A few mods ship recipes in an older format that Minecraft 1.21.1 rejects, so those recipes are simply missing: Create Deco's placard dyeing, Farmer's Respite's coffee berries to red dye, Malum's Create milling for grim talc, and Bountiful Fares' rice milling.
- Create: Design n' Decor logs about 545 loot table errors for blocks that don't exist in this version.
- Sable logs physics settings for a few Copycats+ blocks that don't exist in this version.
- Create Jetpack logs one error the first time its config file is created.
- Create Deep Seas' Abyss dimension isn't available. The mod switches it off in released builds while it's still in development, so the Beneath the Waves chapter ends at the bottom of the ocean instead.
- CC: Tweaked logs "Unknown config option port in address rule" twice at startup. The port limit still works.
- Create: Pantographs and Wires can't use its finer block selection, because Sable (Aeronautics) replaces the same game code. On large or diagonal Pantographs blocks, aim at the part inside the block's own space.
