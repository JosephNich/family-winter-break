# Quest book sources

The quest book in `config/ftbquests/quests/` is built from the chapter files here. Don't edit the `.snbt` files by hand: edit a chapter, then rebuild.

1. Edit or add a chapter in `chapters/` (one JSON file per chapter; format and writing rules in `SPEC.md`).
2. Check it: `python3 tools/quests/validate_chapter.py tools/quests/chapters/*.json`
3. Rebuild: `python3 tools/quests/build_quests.py tools/quests/chapters config/ftbquests/quests`
4. Optional server check: `python3 tools/quests/server_check.py tools/quests/chapters cmds.txt` writes console commands that test every item, block and dimension ID. Run them on a test server, then `python3 tools/quests/server_check.py tools/quests/chapters --parse <server log>` lists any ID the server rejected.
5. Run `packwiz refresh`, commit and push.

Quest IDs come from a hash of each chapter and quest key, so keep keys stable: renaming a key resets that quest's progress for everyone.

`creative_items.txt` and `block_ids_from_lang.txt` are the item and block IDs that exist in the pack, used by the validator. Regenerate them after adding mods.
