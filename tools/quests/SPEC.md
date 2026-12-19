# Quest chapter spec (intermediate JSON)

You write ONE chapter of the FTB Quests book for the "Family Winter Break" modpack (Minecraft 1.21.1, NeoForge).
A converter turns your JSON into FTB Quests files, so you never write SNBT.

## Who plays

A family of about 5 on one server over winter break: parents and kids. The pack owner (a parent) runs the server and likes industry, code and space. Others build, farm, explore, do magic. Keep text friendly, short and concrete. No horror, very little combat. Never mention mods by internal ids in text; use in-game English names.

## Rules from the design doc

- The quest book only points out goals. Every quest is optional and nothing is locked behind one (the book uses "flexible" progression, so players can finish tasks in any order).
- Each quest checks for an item or a block placed, using real item ids from this pack. Use a checkmark task only when the game cannot detect the goal (for example "fly across the map").
- Most rewards are Numismatics coins.
- 8 to 15 quests per chapter. Exactly one final quest (the chapter's capstone from the outline).

## File

Write `tools/quests/chapters/<NN>_<slug>.json` (NN = two-digit order, e.g. `03_beneath_the_waves.json`).

```json
{
  "slug": "beneath_the_waves",
  "order": 3,
  "title": "Beneath the Waves",
  "subtitle": "One short line shown under the chapter title",
  "icon": "create_submarine:some_item",
  "quests": [
    {
      "key": "first_boat",
      "title": "Short Title (max 40 chars)",
      "subtitle": "Optional one-liner (max 70 chars)",
      "description": ["1 to 8 lines, max 220 chars each.", "", "Empty string = blank line. Plain ASCII only (straight quotes, '-' not long dashes)."],
      "icon": "optional item id; default is the first item task's item",
      "tasks": [ {"type": "item", "item": "minecraft:oak_boat", "count": 1} ],
      "rewards": [ {"type": "coins", "spurs": 16} ],
      "deps": ["key_of_an_earlier_quest"],
      "x": 0, "y": 0
    },
    { "key": "...", "final": true, "rewards": [ {"type": "coins", "spurs": 512} ], "...": "..." }
  ]
}
```

### Task types (1 to 3 per quest)

| JSON | Completes when | Notes |
| --- | --- | --- |
| `{"type": "item", "item": "ns:id", "count": N}` | the player has N of the item in their inventory (items are NOT taken) | id must be in `items_named.tsv` |
| `{"type": "observe", "block": "ns:id"}` | the player looks at a placed block of that type | use for "build / place X"; id must be a real block id (`block_ids_from_lang.txt`); most block ids equal their item id |
| `{"type": "dimension", "dimension": "ns:id"}` | the player enters the dimension | allowed: minecraft:the_nether, minecraft:the_end, create_abyss:abyss, rocketnautics:moon, rocketnautics:deep_space |
| `{"type": "checkmark", "title": "I did it!"}` | the player ticks it | only for goals the game can't detect; give a short title |

Any task may have an optional `"title"` (max 40 chars).

### Rewards (exactly one per quest)

`{"type": "coins", "spurs": S}` where S is:
- 16 (a sprocket) for small steps,
- 64 (a cog) for real milestones,
- 128 (two cogs) for big builds,
- 512 (eight cogs) for the chapter's final quest only.

### Layout

Grid units; quests at least 1.5 apart (2 is comfortable). Read left to right: start near x=0, the final quest on the right, side branches above/below (y between -4 and 4). Dependencies draw lines; use them for the natural order, but keep them light (most quests depend on at most one earlier quest).

## Look things up, don't guess

- `items_named.tsv` (id, English name, jar): every item in the pack's creative tabs. `grep -i` it.
- `block_ids_from_lang.txt`: block ids.
- Mod jars (read only, never run): the `mods/` folder of a test install (run packwiz-installer-bootstrap with `-g -s client` into an empty folder). Recipes are in `data/<ns>/recipe/`, names in `assets/<ns>/lang/en_us.json`, guide text in Ponder/Patchouli/guide books. Use these to describe how to get or build things accurately. If you are not sure how something works, describe the goal, not the steps ("Follow the Ponder scene for the reactor").
- Validate before you finish: `python3 tools/quests/validate_chapter.py <your file>` must print OK. Fix every ERROR; read every warning.
