# Kid-friendly character sheets: research notes

Why: Levi (9) is playing for the first time. These notes drive `props/session-3/Levi-Character-Sheets.pdf` and `props/generators/make_levi_sheets.py`.

## What the research says
- **Pregens beat building from scratch for new players.** Character creation is daunting and slow. The Starter Set pregens come with abilities filled in and a backstory with ideals, bonds and flaws, and they walk the player through features and level-ups. One drawback noted: two of the five are fighters, which overlaps. (GamingTrend review of the Starter Set; D&D Beyond forum threads.)
- **Kid sheets use shapes and colors for key stats.** The Kids' D&D Player Character Pack makes a "Simple Sheet" for elementary-age players with shapes and colors for HP, AC, Initiative, Speed and Perception, suggests adding drawn symbols for pre-readers, and has the DM keep the matching full sheet behind the screen. It also suggests that kids 11+ who have played a few times can use the full sheet. (thekidstablednd.itch.io)
- **Plain-language skills help.** A DMs Guild sheet defines skills in the player's voice ("Insight: I know how people feel and can tell when they're lying"). Another sheet uses prompts such as "I want to try and do...". Color-coding skills to their ability helps too. (Dragonlance D&D Game Blog roundup, 2019.)
- **Fighter and Barbarian are the usual first picks.** Barbarian's Rage is simple, though a Fighter's Action Surge is easy to forget. Evidence on Rogue and Ranger for young players is thin. Many kids find choosing a class the scariest part. (Roll20, CBR, Screen Rant and similar guides; community forums.)
- **Evidence quality:** practitioner experience and forum posts, not studies. Official D&D is rated 12+.

## Design rules applied to Levi's sheets
1. One page per class, action-first: "On my turn I do ONE of these."
2. Big shapes for HP, AC, Speed, Notice (passive Perception), Go First (initiative).
3. Color-coded action labels (attack, special, spell, heal) using colored borders so they print without background graphics.
4. Tick boxes for limited-use powers.
5. Plain-language skill lines with the bonus included. No math for the player.
6. A "My character" prompt with blanks (loves, scared of, wants) so Levi fills it in, never the DM.
7. A "Stuck? Say: I want to try to..." line on every page.
8. The DM keeps the full numbers in the companion page.
9. A separate one-page "How to Play" card.

## Verification of numbers (what was checked against what)
- **Creatures:** all 13 checked field by field against the 2014 SRD data (dnd5eapi.co). Three errors found and fixed: blink dog bite is 1d6+1, giant fire beetle has blindsight 30 ft, and the swarm of ravens' Beaks has reach 5 ft.
- **Barbarian, Fighter, Rogue, Ranger:** class features at levels 1 to 3 checked against SRD level data (rage uses and damage, action surge, sneak attack dice, ranger spells known and slots).
- **Totem Warrior (Eagle), Battle Master maneuvers, Beast Master / Primal Companion, Artificer (Armorer), Light domain spells:** checked against the 5etools data mirror on GitHub (PHB and TCE text). Used only to confirm numbers. The 5e.tools website itself returned 403 to automated requests.
- **Corrections found:** the Ranger's Beast of the Sky has 16 HP at level 3 (not 20), does 1d4+5, and is commanded with a bonus action. The Ranger's Archery style makes the longbow +7. The Artificer's thunder gauntlets also give enemies disadvantage on attacks against others.
- **Still unconfirmed:** Judy's sheet (not on file), Dormir's level-3 sheet, and the Baldur's Gate district name "Lower City."
