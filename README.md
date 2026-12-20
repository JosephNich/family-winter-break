# Family Winter Break

A Minecraft 1.21.1 modpack for the family's winter break server. It's built around Create: airships, trains, submarines, oil, a nuclear reactor, a trip to the Moon, and computers you can program in Lua or Python. Around that there's farming and cooking, magic, building, colonies, an economy with real coins, and a winter festival. The quest book has 13 chapters of optional goals that pay out coins.

- **Minecraft** 1.21.1 with **NeoForge 21.1.268** and **Java 21**
- **Pack URL** (what the launcher and server install from): `https://josephnich.github.io/family-winter-break/pack.toml`
- Changes between versions are listed in [`CHANGELOG.md`](CHANGELOG.md).

## Install on a family PC

You do this once per computer. After that, every launch updates the pack by itself.

1. Install [Prism Launcher](https://prismlauncher.org/) and sign in with your Microsoft account.
2. Click **Add Instance**. Choose **Vanilla** and version **1.21.1**. Under **Mod loader**, pick **NeoForge** version **21.1.268**. Name it `Family Winter Break` and click **OK**.
3. Download `packwiz-installer-bootstrap.jar` from the [packwiz-installer-bootstrap releases page](https://github.com/packwiz/packwiz-installer-bootstrap/releases). Right-click the new instance, choose **Folder**, open the `minecraft` folder (it may be called `.minecraft`), and put the jar there.
4. Right-click the instance, choose **Edit** → **Settings** → **Custom commands**. Tick **Custom commands** and paste this into **Pre-launch command**:

   ```
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://josephnich.github.io/family-winter-break/pack.toml
   ```

5. In the same Settings window, open **Java** and set **Maximum memory allocation** to `8192` MiB (8 GB).
6. Click **Launch**. The first launch downloads every mod, which takes a few minutes. A small window shows the progress.
7. In the game, click **Multiplayer** and add the server address the pack owner gives you.

**Updating:** nothing to do. Each launch checks the pack and downloads only what changed. If the server says your mods don't match, close the game and launch it again.

## Playing

- **Quest book:** click **Quests** at the top left of your inventory screen. You can also set a key for **Open Quests** in Controls. Every quest is optional and pays coins.
- **Family team:** one person clicks **My Team** at the top left of the inventory, makes a party and invites everyone. The party shares quest progress, and its members can use each other's claimed land.
- **Sleeping:** getting into a bed only rests. Click **Sleep** (or press Enter) to count. When three of five players are sleeping, the night skips.
- **Tall mountains:** drill for oil in valleys or on the coast. From a mountaintop, a pumpjack needs hundreds of pipes to reach the oil, and the Oil Hammer's distance hint only works below about y160. Create rope pulleys can reach the full height of the world (the limit went from 384 to 1,088 blocks), so a rope can go from a peak down to the valley floor.

## Set up the server (pack owner)

The server installs from the same pack URL, skipping the mods that only run on a PC.

1. Install **Java 21**. On a Mac, `/usr/libexec/java_home -v 21` prints where it is. Newer Java versions aren't tested with this pack.
2. Download the NeoForge 21.1.268 installer from [neoforged.net](https://neoforged.net/) into an empty folder and run:

   ```
   java -jar neoforge-21.1.268-installer.jar --installServer
   ```

3. Put `packwiz-installer-bootstrap.jar` in the same folder. Open `run.sh` (`run.bat` on Windows) and add this line before the line that starts the server. If `java` isn't Java 21 on that machine, use the full path to Java 21 in both lines.

   ```
   java -jar packwiz-installer-bootstrap.jar -g -s server https://josephnich.github.io/family-winter-break/pack.toml
   ```

4. Set the memory in `user_jvm_args.txt` to `-Xmx12G` (10–12 GB).
5. Run `run.sh` once. Read [Minecraft's EULA](https://aka.ms/MinecraftEULA), and if you agree, set `eula=true` in `eula.txt`.
6. In `server.properties`, set `allow-flight=true`. Minecraft kicks players it thinks are flying, and it doesn't always understand modded movement. This turns that check off, which is normal for modded servers and safe for a family one. Also set `level-seed=1528712900291385439`, the seed tested with this pack. Also set `max-tick-time=180000` (3 minutes instead of the default 1), so one very long pause doesn't make Minecraft shut the server down.
7. Run `run.sh` again to generate the world.

**Updating:** when a new pack version is published, restart the server right away, before anyone starts their game. `run.sh` installs the update before the server starts. A game on the new version can crash when it joins a server still on the old one.

### Before the real world is created

These settings only affect new worlds, so check them before the family's world is made.

- **Terrain:** `config/tectonic.json` sets tall terrain: height limit y1024, mountain ranges up to about y540–600 with gentle slopes, and no islands. Unlike most settings, this one also changes existing worlds: an older world grows taller, and new chunks use the new terrain. So never change it on a world you want to keep; start a new world instead. After replacing a world, run `bluemap maps` in the server console, then `bluemap purge <map>` for each map, so the web map doesn't show the old world.
- **Spawn:** with seed `1528712900291385439`, the game's own spawn is on a mostly-water coast. After the first start, run `/setworldspawn 3128 339 1160` and `/gamerule spawnRadius 0`. That's a plateau on the mainland, with mountains to the south and east, a village nearby and the sea below to the west.
- **Pre-generate the map:** after setting the spawn, run `/chunky center 3128 1160`, `/chunky radius 1500` and `/chunky start` in the Overworld. On the test Mac the tall terrain generated at about 11–13 chunks a second in the mountains and 25–38 near spawn, so that takes roughly 15–55 minutes. Then go to the Nether and run `/chunky radius 1000` and `/chunky start` (a few minutes). Later, when nobody is playing, run the Overworld again with radius 3000 (about 1–3½ hours), and `/dh pregen start minecraft:overworld 3128 1160 256` for the far view (about 4–6 hours; `/dh pregen status` shows progress). A slower PC takes longer, so start these in the evening. Seasons don't move while nobody is online, so the world is still in early spring when everyone joins. If Chunky says a task was already started, for example after you replace a test world, run `/chunky confirm` to start a new one.
- **Sleeping:** run `/gamerule playersSleepingPercentage 50`, so three of five players sleeping skips the night.
- **Backups:** after the first backup, the chat and log show its size. If one backup is bigger than about 2.3 GB, fewer than 10 fit in the 25 GB limit. Then raise `maxDiskSize` in the pack's `config/simplebackups-common.toml` (whole numbers only, like `"60 GB"`) if the disk has room.
- **First coins:** build a trading post at spawn with Numismatics **creative Vendors** that buy crops, ingots and Create parts. That's how coins first get into the economy.

### Settings the pack already ships

| What | Setting |
| --- | --- |
| Seasons | The world starts in early spring. Seasons only move while someone is online (Serene Seasons) |
| Sleeping | Getting into bed only rests. Click **Sleep** (or press Enter) to count toward skipping the night, which then skips at once |
| Snowy Spirit | Winter Time follows the real calendar (Dec 20 to Jan 30) |
| MineColonies | Colony raids are off. Raider camps still appear in the world |
| Village Bounties | Bounties pay coins: easy 1–2 bevels, medium 1–3 sprockets, hard about 3–5 sprockets, elite 2–4 cogs |
| Embers | Adds no ore of its own here. Lead comes from TFMG and Create Nuclear, silver from Chemica's deepslate silver ore |
| Distant Horizons | The server generates far terrain out to each player's Distant Horizons render distance: 4,096 blocks by default, with fog thickening from about 2 km, and up to 8,192 for anyone who raises theirs to 512. Update prompts are off so everyone stays on the pack's version. It leaves Minecraft's own graphics settings alone, so clouds stay on for The Weather Update's storms. Its far-away clouds and beacon beams are off, because on Macs they made it switch off all far terrain |
| Backups | Simple Backups saves every 2 hours while someone is online and keeps up to 10 (at most 25 GB per world) |
| BlueMap | Web map at `http://<server address>:8100` on your home network. Don't forward that port on the router. `config/bluemap/packs/fwb-overworld-height` tells it the real world height, so ocean floors show |
| Rockets | `moonlight-global-datapacks/fwb-space-height-1088` makes space and the Moon as tall as the Overworld. Without it, Cosmonautics crashes the server when a ship reaches space. Never remove it from a world that has used it |
| Airships | `moonlight-global-datapacks/fwb-airship-atmosphere` makes the air thin more slowly with height, so balloons lift over the tall mountains about as well as they did over the old ones |
| Airship physics | Sable works out ship movement in 4 steps per tick instead of 2 (`config/sable-server.toml`), so a falling ship is much less likely to end up inside the ground or fall out of the world |
| Create | The rope pulley limit is 1,088 blocks instead of 384 (`config/create-server.toml`), the full height of the world |
| Productive Bees | Growing a tree never adds a Productive Bees nest (`treeGrowNestChance = 0.0`); vanilla bee nests still appear as usual. With the default, one tree could make every later tree of its kind get a nest until the server restarted. `moonlight-global-datapacks/fwb-productivelib-classic-upgrades` keeps ProductiveLib's honeycomb and honey-block upgrade recipes working (ProductiveLib comes inside Productive Farming). Honeycomb blocks weigh 4 times as much on airships, because Productive Bees marks them as extra heavy for Sable |
| Spark | Its always-on background profiler is off (`config/spark/config.json`), because it crashes Java on Apple-silicon Macs. For a profile, run `/spark profiler start --force-java-sampler`. Without that flag, `/spark profiler start` uses the same profiler and can crash Java the same way |
| Claims and teams | Open Parties and Claims uses FTB Teams, so quest teams and claim parties are the same. Make one FTB team for the family |

## Python on in-game computers

[python-computer-craft](https://github.com/neumond/python-computer-craft) lets Python scripts on the owner's PC control CC: Tweaked computers in the game. It's an alpha project, so only use it with people you trust.

1. On the owner's PC: `python -m pip install computercraft` (Python 3.8 or newer), then `python -m computercraft.server`. It listens on port 8000.
2. On an in-game computer: `wget http://192.168.0.107:8000 py`, then run `py`. If the server runs on the owner's PC, `http://127.0.0.1:8000` works too.

CC: Tweaked normally blocks home-network addresses. This pack allows only port 8000, on the owner's PC at `192.168.0.107` and on the server PC itself, in `config/computercraft-server.toml`. If the owner's PC gets a different address, change the rule there. Reserving that address for the PC in the router's settings avoids this. If the server runs on a different PC, the owner's PC firewall must allow port 8000.

## Troubleshooting

- **Can't join ("mod mismatch", missing mods, or a long error about unknown keys):** close the game and launch it again from Prism so the pack updates.
- **Low FPS:** lower the Distant Horizons render distance in its settings (the button on the video settings screen).
- **No storm clouds:** Options → Video Settings → Clouds → Fancy. Versions before 0.1.5 switched clouds off.
- **Game runs out of memory:** raise the instance's memory to 10 GB.

## Mods

<!-- MODLIST:START -->
136 files, including the libraries other mods need.

| Mod | File | From | Installs on |
| --- | --- | --- | --- |
| Advanced Peripherals | `AdvancedPeripherals-1.21.1-0.8.2a.jar` | [Modrinth](https://modrinth.com/mod/SOw6jD6x) | Both |
| Ambient FX | `ambientfx-0.4.0-mc1.21.1.jar` | [CurseForge](https://www.curseforge.com/projects/1827459) | Client only |
| Amendments | `amendments-1.21-2.3.7-neoforge.jar` | [Modrinth](https://modrinth.com/mod/6iTJugQR) | Both |
| AppleSkin | `appleskin-neoforge-mc1.21-3.0.9.jar` | [Modrinth](https://modrinth.com/mod/EsAfCjCV) | Both |
| Architectury API | `architectury-13.0.12-neoforge.jar` | [Modrinth](https://modrinth.com/mod/lhGA9TYQ) | Both |
| Ars Creo | `ars_creo-1.21.1-5.4.0.jar` | [Modrinth](https://modrinth.com/mod/fZ324GMc) | Both |
| Ars Nouveau | `ars_nouveau-1.21.1-5.14.0.jar` | [Modrinth](https://modrinth.com/mod/TKB6INcv) | Both |
| Ars Technica | `ars_technica-1.21.1-2.7.6.jar` | [CurseForge](https://www.curseforge.com/projects/1096161) | Both |
| Atmospheric Nether | `atmospheric_nether_neoforge-2.0.0-1.21.0-1.jar` | [Modrinth](https://modrinth.com/mod/KD9xXJbY) | Both |
| Balm | `balm-neoforge-1.21.1-21.0.68.jar` | [Modrinth](https://modrinth.com/mod/MBAkmtvl) | Both |
| BlockUI | `blockui-1.0.212-1.21.1-snapshot.jar` | [CurseForge](https://www.curseforge.com/projects/522992) | Both |
| BlueMap | `bluemap-5.7-neoforge.jar` | [Modrinth](https://modrinth.com/mod/swbUV1cr) | Server only |
| Brewin' And Chewin' | `BrewinAndChewin-neoforge-4.5.0+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/hIu9KJTT) | Both |
| Caelus API | `caelus-neoforge-7.0.1+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/40FYwb4z) | Both |
| Carry On | `carryon-neoforge-1.21.1-2.2.5.8.jar` (pinned) | [Modrinth](https://modrinth.com/mod/joEfVgkn) | Both |
| Carry On + Create Aeronautics Compat | `CarryOnAeroCompat-1.21.1-1.1.1.jar` | [Modrinth](https://modrinth.com/mod/MpnDZ1Lx) | Both |
| CC: Numismatics | `ccnumismatics-1.0.0.jar` | [CurseForge](https://www.curseforge.com/projects/1604388) | Both |
| CC: Tweaked | `cc-tweaked-1.21.1-forge-1.122.0.jar` | [Modrinth](https://modrinth.com/mod/gu7yAYhd) | Both |
| CC:C Bridge | `cccbridge-mc1.21.1-v1.7.3-neoforge.jar` | [Modrinth](https://modrinth.com/mod/fXt291FO) | Both |
| Chalk | `chalk-neoforge-1.21.1-2.0.6.jar` | [Modrinth](https://modrinth.com/mod/YWGP4Y1d) | Both |
| Chemica | `chemica-1.21.1-0.7.2.jar` | [Modrinth](https://modrinth.com/mod/E6GusVzz) | Both |
| Chunky | `Chunky-NeoForge-1.4.23.jar` | [Modrinth](https://modrinth.com/mod/fALzjamp) | Both |
| Cloth Config API | `cloth-config-15.0.166-neoforge.jar` | [Modrinth](https://modrinth.com/mod/9s6osm5g) | Both |
| Clumps | `Clumps-neoforge-1.21.1-19.0.0.1.jar` | [Modrinth](https://modrinth.com/mod/Wnxd13zP) | Both |
| Comforts | `comforts-neoforge-9.0.5+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/SaCpeal4) | Both |
| Construction Wand - KOTS | `constructionwand-kots-1.21.1-2.16.13.jar` | [Modrinth](https://modrinth.com/mod/76H3XX6b) | Both |
| Controlling | `Controlling-neoforge-1.21.1-19.0.7.jar` | [Modrinth](https://modrinth.com/mod/xv94TkTM) | Client only |
| Cooking for Blockheads | `cookingforblockheads-neoforge-1.21.1-21.1.26.jar` | [Modrinth](https://modrinth.com/mod/vJnhuDde) | Both |
| Create | `create-1.21.1-6.0.10.jar` (pinned) | [Modrinth](https://modrinth.com/mod/LNytGWDc) | Both |
| Create Aeronautics | `create-aeronautics-bundled-1.21.1-1.3.3.jar` | [Modrinth](https://modrinth.com/mod/oWaK0Q19) | Both |
| Create Aeronautics: Transmission & Linkage | `create_aeronautics_transmission_linkage-0.2.9.jar` | [Modrinth](https://modrinth.com/mod/Y1dq5ioE) | Both |
| Create Cosmonautics | `cosmonautics-26.12.310.jar` | [Modrinth](https://modrinth.com/mod/micg1iTH) | Both |
| Create Creative Survival Recipes | `create_creative-1.0.1-neoforge-1.21.1.jar` | [CurseForge](https://www.curseforge.com/projects/1654869) | Both |
| Create Deco | `createdeco-2.1.3.jar` | [Modrinth](https://modrinth.com/mod/sMvUb4Rb) | Both |
| Create Deep Seas [BETA] | `create_submarine-3.4.8.jar` | [Modrinth](https://modrinth.com/mod/mva5q4qZ) | Both |
| Create Jetpack | `create_jetpack-forge-5.2.1.jar` | [Modrinth](https://modrinth.com/mod/UbFnAd4l) | Both |
| Create Nuclear | `createnuclear-2.0.2-neoforge.jar` | [Modrinth](https://modrinth.com/mod/z611fdf7) | Both |
| Create Ore Excavation | `createoreexcavation-1.21-1.6.8.jar` | [Modrinth](https://modrinth.com/mod/ResbpANg) | Both |
| Create Propulsion: Simulated | `createpropulsion-2.1.jar` | [Modrinth](https://modrinth.com/mod/ApkoHNO9) | Both |
| Create Railways Navigator | `createrailwaysnavigator-0.10.1-beta+mc1.21.1-neoforge.jar` | [Modrinth](https://modrinth.com/mod/Dq3STxps) | Both |
| Create Slice & Dice | `sliceanddice-4.3.4-neoforge.jar` | [Modrinth](https://modrinth.com/mod/GmjmRQ0A) | Both |
| Create: Avionics — ComputerCraft for Aeronautics | `create_avionics-neoforge-1.21.1-0.7.0.jar` | [Modrinth](https://modrinth.com/mod/h4nsLvjf) | Both |
| Create: Connected | `create_connected-1.3.4-mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/Vg5TIO6d) | Both |
| Create: Copycats+ | `copycats-3.0.11+mc.1.21.1-neoforge.jar` | [Modrinth](https://modrinth.com/mod/UT2M39wf) | Both |
| Create: Design n' Decor | `Design-n-Decor-1.21.1-2.2b.jar` | [Modrinth](https://modrinth.com/mod/x49wilh8) | Both |
| Create: Design n' Decor - Aeronautics Compat | `dnd_aero_compat-1.0.0.jar` | [Modrinth](https://modrinth.com/mod/KhnOEVjA) | Both |
| Create: Dragons Plus | `CreateDragonsPlus-1.11.9.jar` | [Modrinth](https://modrinth.com/mod/dzb1a5WV) | Both |
| Create: Enchantment Industry | `create-enchantment-industry-2.5.4b.jar` | [Modrinth](https://modrinth.com/mod/JWGBpFUP) | Both |
| Create: Interiors | `interiors-1.21.1-neoforge-0.6.1.jar` | [Modrinth](https://modrinth.com/mod/r4Knci2k) | Both |
| Create: Numismatics | `CreateNumismatics-1.1.0+neoforge-mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/Jdbbtt0i) | Both |
| Create: Pantographs & Wires | `pantographsandwires-neoforge-1.21.1-beta-0.2.3-C6.jar` (pinned) | [Modrinth](https://modrinth.com/mod/VzdCnMqW) | Both |
| Create: Power Loader | `create_power_loader-2.0.5-mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/wPQ6GgFE) | Both |
| Create: TFMG Community Edition | `tfmg-1.21.1-1.3.3a-community.jar` (pinned) | [Modrinth](https://modrinth.com/mod/hC1xYvnS) | Both |
| Create: The Factory Must Work! | `TFMW-CE-2.1.2.jar` | [CurseForge](https://www.curseforge.com/projects/1652099) | Both |
| Create: Tweaked Controllers | `create_tweaked_controllers-1.21.1-1.2.7.jar` | [Modrinth](https://modrinth.com/mod/H6bJ8Ju4) | Both |
| CreativeCore | `CreativeCore_NEOFORGE_v2.13.59_mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/OsZiaDHq) | Both |
| Curios API | `curios-neoforge-9.6.1+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/vvuO3ImH) | Both |
| Distant Horizons | `DistantHorizons-3.4.1-1.21.1-fabric-neoforge.jar` | [Modrinth](https://modrinth.com/mod/uCdwusMi) | Both |
| Domum Ornamentum | `domum-ornamentum-1.0.237-snapshot-main.jar` | [CurseForge](https://www.curseforge.com/projects/527361) | Both |
| DragonLib | `dragonlib-3.1.0-beta.3+mc1.21.1-neoforge.jar` | [Modrinth](https://modrinth.com/mod/sbIsGaOV) | Both |
| Effortless Building | `effortlessbuilding-4.2+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/DYtfQEYj) | Both |
| Embers Re-Ignited | `embers-reignited-1.21.1-1.5.9.jar` | [Modrinth](https://modrinth.com/mod/8znVCTxA) | Both |
| Explorer's Compass | `ExplorersCompass-1.21.1-3.4.0-neoforge.jar` | [Modrinth](https://modrinth.com/mod/RV1qfVQ8) | Both |
| Exposure | `exposure-neoforge-1.21.1-1.9.21.jar` | [Modrinth](https://modrinth.com/mod/hB899VmG) | Both |
| Fairy Lights | `fairylights-neoforge-1.21.1-1.3.1.jar` | [Modrinth](https://modrinth.com/mod/wKhMANDF) | Both |
| Farmer's Delight | `FarmersDelight-1.21.1-1.3.4.jar` | [Modrinth](https://modrinth.com/mod/R2OftAxM) | Both |
| Farmer's Respite Unofficial Port | `farmersrespite-1.21.1-3.0.1.jar` | [Modrinth](https://modrinth.com/mod/AioQLjKj) | Both |
| FerriteCore | `ferritecore-7.0.3-neoforge.jar` | [Modrinth](https://modrinth.com/mod/uXXizFIs) | Both |
| FTB Library (NeoForge) | `ftb-library-neoforge-2101.1.41.jar` | [CurseForge](https://www.curseforge.com/projects/404465) | Both |
| FTB Quests (NeoForge) | `ftb-quests-neoforge-2101.1.42.jar` | [CurseForge](https://www.curseforge.com/projects/289412) | Both |
| FTB Teams (NeoForge) | `ftb-teams-neoforge-2101.1.12.jar` | [CurseForge](https://www.curseforge.com/projects/404468) | Both |
| FTB XMod Compat | `ftb-xmod-compat-neoforge-21.1.15.jar` | [CurseForge](https://www.curseforge.com/projects/889915) | Both |
| Geckolib | `geckolib-neoforge-1.21.1-4.9.6.jar` | [Modrinth](https://modrinth.com/mod/8BmcQJ2H) | Both |
| GlitchCore | `GlitchCore-neoforge-1.21.1-2.1.0.2.jar` | [Modrinth](https://modrinth.com/mod/s3dmwKy5) | Both |
| Gravestone and Sable Compatibility Patch | `gravestone_sable_compat-1.0.0.jar` | [Modrinth](https://modrinth.com/mod/xJqwA0XO) | Both |
| GraveStone Mod | `gravestone-neoforge-1.21.1-1.0.40.jar` | [Modrinth](https://modrinth.com/mod/RYtXKJPr) | Both |
| HexCast NEOFORGED | `hexcast-neoforged-1.21.1-0.11.1-19+neoforge.1.21.1.jar` | [Modrinth](https://modrinth.com/mod/lZGsiJ1L) | Both |
| ImmediatelyFast | `ImmediatelyFast-NeoForge-1.6.15+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/5ZwdcRci) | Client only |
| Immersive Melodies | `immersive_melodies-neoforge-0.8.6+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/TaSmHw8V) | Both |
| Jade 🔍 | `Jade-1.21.1-NeoForge-15.11.0.jar` | [Modrinth](https://modrinth.com/mod/nvQzSEkH) | Both |
| Just Enough Items (JEI) | `jei-1.21.1-neoforge-19.76.1.484.jar` | [Modrinth](https://modrinth.com/mod/u6dRKJwZ) | Both |
| Kiwi 🥝 | `Kiwi-1.21.1-NeoForge-15.8.9.jar` | [Modrinth](https://modrinth.com/mod/ufdDoWPd) | Both |
| Kotlin for Forge | `kotlinforforge-5.13.0-all.jar` | [Modrinth](https://modrinth.com/mod/ordsPcFz) | Both |
| Lithium | `lithium-neoforge-0.15.4+mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/gvQqBUqZ) | Both |
| Lithostitched | `lithostitched-1.8.1-neoforge-21.1.jar` | [Modrinth](https://modrinth.com/mod/XaDC71GB) | Both |
| Lodestone | `lodestone-1.21.1-1.8.2.jar` | [Modrinth](https://modrinth.com/mod/bN3xUWdo) | Both |
| Macaw's Bridges | `mcw-bridges-3.1.2-mc1.21.1neoforge.jar` | [Modrinth](https://modrinth.com/mod/GURcjz8O) | Both |
| Macaw's Roofs | `mcw-roofs-2.3.2-mc1.21.1neoforge.jar` | [Modrinth](https://modrinth.com/mod/B8jaH3P1) | Both |
| Macaw's Windows | `mcw-mcwwindows-2.4.2-mc1.21.1neoforge.jar` | [Modrinth](https://modrinth.com/mod/C7I0BCni) | Both |
| Malum | `malum-1.21.1-1.8.2.jar` | [Modrinth](https://modrinth.com/mod/jgzwYsAN) | Both |
| MezzConfig | `mezz_config-1.21.1-neoforge-0.7.5-standalone.jar` | [Modrinth](https://modrinth.com/mod/7tEfOcA7) | Both |
| MineColonies | `minecolonies-1.1.1448-1.21.1-snapshot.jar` | [CurseForge](https://www.curseforge.com/projects/245506) | Both |
| ModernFix | `modernfix-neoforge-5.28.0+mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/nmDcB62a) | Both |
| Moonlight Lib | `moonlight-1.21.1-3.9.6-neoforge.jar` | [Modrinth](https://modrinth.com/mod/twkfQtEc) | Both |
| Mouse Tweaks | `MouseTweaks-neoforge-mc1.21-2.26.1.jar` | [Modrinth](https://modrinth.com/mod/aC3cM3Vq) | Client only |
| Multi-Piston | `multipiston-1.2.58-1.21.1.jar` | [CurseForge](https://www.curseforge.com/projects/303278) | Both |
| Naturalist | `naturalist-2.0.7-neoforge-1.21.1.jar` | [Modrinth](https://modrinth.com/mod/F8BQNPWX) | Both |
| Nature's Aura | `NaturesAura-41.10.jar` | [Modrinth](https://modrinth.com/mod/4cJkN3aF) | Both |
| Nature's Compass | `NaturesCompass-1.21.1-3.4.0-neoforge.jar` | [Modrinth](https://modrinth.com/mod/fPetb5Kh) | Both |
| Nullscape | `Nullscape_1.21.x_v1.2.14.jar` | [Modrinth](https://modrinth.com/mod/LPjGiSO4) | Both |
| Open Parties and Claims | `open-parties-and-claims-neoforge-1.21.1-0.34.1.jar` | [Modrinth](https://modrinth.com/mod/gF3BGWvG) | Both |
| Patchouli | `Patchouli-1.21.1-93-NEOFORGE.jar` | [Modrinth](https://modrinth.com/mod/nU0bVIaL) | Both |
| PAUCAL | `paucal-0.7.0+neoforge-1.21.1.jar` | [Modrinth](https://modrinth.com/mod/TZo2wHFe) | Both |
| Polymorph | `polymorph-neoforge-1.2.0+1.21.1.jar` | [Modrinth](https://modrinth.com/mod/tagwiZkJ) | Both |
| Productive Bees | `productivebees-1.21.1-13.13.0.jar` (pinned) | [Modrinth](https://modrinth.com/mod/jH6iiqkd) | Both |
| Productive Farming | `productivefarming-1.21.1-0.5.3.jar` | [CurseForge](https://www.curseforge.com/projects/944463) | Both |
| Sable | `sable-neoforge-1.21.1-2.0.6.jar` | [Modrinth](https://modrinth.com/mod/T9PomCSv) | Both |
| Searchables | `Searchables-neoforge-1.21.1-1.0.2.jar` | [Modrinth](https://modrinth.com/mod/fuuu3xnx) | Client only |
| Serene Seasons | `SereneSeasons-neoforge-1.21.1-10.1.0.9.jar` | [Modrinth](https://modrinth.com/mod/e0bNACJD) | Both |
| Simple Backups | `SimpleBackups-1.21-4.0.30.jar` | [Modrinth](https://modrinth.com/mod/fzSKSXVK) | Both |
| Sleeping Overhaul 2 | `SleepingOverhaul-2.1.0-NeoForge-1.21.1.jar` | [Modrinth](https://modrinth.com/mod/EghRExXx) | Both |
| Snow! Real Magic! ⛄ | `SnowRealMagic-1.21.1-NeoForge-12.2.11.jar` | [Modrinth](https://modrinth.com/mod/iJNje1E8) | Both |
| Snowy Spirit | `snowyspirit-1.21.1-3.2.3-neoforge.jar` | [Modrinth](https://modrinth.com/mod/UiFDlI7w) | Both |
| Sodium | `sodium-neoforge-0.8.13+mc1.21.1.jar` (pinned) | [Modrinth](https://modrinth.com/mod/AANobbMI) | Client only |
| Sophisticated Backpacks | `sophisticatedbackpacks-1.21.1-3.26.27.2292.jar` | [Modrinth](https://modrinth.com/mod/TyCTlI4b) | Both |
| Sophisticated Backpacks Create Integration | `sophisticatedbackpackscreateintegration-1.21.1-0.2.3.194.jar` | [Modrinth](https://modrinth.com/mod/s85zLEDe) | Both |
| Sophisticated Core | `sophisticatedcore-1.21.1-1.5.51.2541.jar` | [Modrinth](https://modrinth.com/mod/nmoqTijg) | Both |
| Sophisticated Storage | `sophisticatedstorage-1.21.1-1.6.30.2280.jar` | [Modrinth](https://modrinth.com/mod/hMlaZH8f) | Both |
| Sophisticated Storage Create Integration | `sophisticatedstoragecreateintegration-1.21.1-0.1.25.260.jar` | [Modrinth](https://modrinth.com/mod/MJ0hdevs) | Both |
| Sound Physics Remastered | `sound-physics-remastered-neoforge-1.21.1-1.5.5.jar` | [Modrinth](https://modrinth.com/mod/qyVF9oeo) | Client only |
| spark | `spark-1.10.124-neoforge.jar` | [Modrinth](https://modrinth.com/mod/l6YH9Als) | Both |
| Spice of Life Onion | `Spice of Life Onion_NEOFORGE_v1.5.7_mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/eHGYGKJz) | Both |
| Steam 'n' Rails Neoforge | `railways-0.3.0-beta.2+neoforge-mc1.21.1.jar` | [Modrinth](https://modrinth.com/mod/L3Jv0QZI) | Both |
| Structurize | `structurize-1.0.840-1.21.1.jar` | [CurseForge](https://www.curseforge.com/projects/298744) | Both |
| Supplementaries | `supplementaries-1.21.1-4.1.7-neoforge.jar` | [Modrinth](https://modrinth.com/mod/fFEIiSDQ) | Both |
| Tectonic | `tectonic-3.0.28-neoforge-21.1.jar` | [Modrinth](https://modrinth.com/mod/lWDHr9jE) | Both |
| Terralith | `Terralith_1.21.1_v2.6.2_Neoforge.jar` (pinned) | [Modrinth](https://modrinth.com/mod/8oi3bsk5) | Both |
| The Weather Update | `weatherupdate-neoforge-1.21.1-1.0.0.jar` | [CurseForge](https://www.curseforge.com/projects/1641151) | Both |
| Tide 2 | `tide-neoforge-1.21.1-2.1.1.jar` | [Modrinth](https://modrinth.com/mod/die1AF7i) | Both |
| TownTalk | `towntalk-1.2.0.jar` | [CurseForge](https://www.curseforge.com/projects/900364) | Both |
| TrashSlot | `trashslot-neoforge-1.21.1-21.1.11.jar` | [Modrinth](https://modrinth.com/mod/vRYk0bv7) | Both |
| Village Bounties | `village_bounties-1.3_1.21.1.jar` | [Modrinth](https://modrinth.com/mod/q3FFq595) | Both |
| Waystones | `waystones-neoforge-1.21.1-21.1.48.jar` | [Modrinth](https://modrinth.com/mod/LOpKHB2A) | Both |
| Waystones: Sable (Create Aeronautics Addon) | `waystonessable-2.0.0-SNAPSHOT.jar` | [Modrinth](https://modrinth.com/mod/BxhPGfcK) | Both |
| Xaero's Minimap | `xaerominimap-neoforge-1.21.1-26.6.0.jar` | [Modrinth](https://modrinth.com/mod/1bokaNcj) | Both |
| Xaero's World Map | `xaeroworldmap-neoforge-1.21.1-1.47.0.jar` | [Modrinth](https://modrinth.com/mod/NcUtCpym) | Both |
<!-- MODLIST:END -->
