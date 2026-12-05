"""Part 4: appendices."""
from h import *
import statblocks as sb
from p3 import GOBBET_BLOCK, GOBBET_FORMS


HB = lambda name, line1, line2, body, note: '<div class="stat"><h4>%s</h4><div class="meta">%s</div><p>%s</p><p class="x">%s</p><div class="tablenote"><b>At this table:</b> %s</div></div>' % (name, line1, line2, body, note)
SQUAWK = HB('Squawk (gossip pigeon)', 'Tiny beast, unaligned (homebrew, based on a raven)', '<b>Armor Class</b> 12 | <b>Hit Points</b> 3 (1d4+1) | <b>Speed</b> 10 ft., fly 50 ft.', 'STR 2 (-4), DEX 14 (+2), CON 10 (+0), INT 8 (-1), WIS 12 (+1), CHA 14 (+2). <b>Skills</b> Perception +3, Persuasion +4. <b>Senses</b> passive Perception 13. <b>Languages</b> Common. <b>Challenge</b> 0 (0 XP). <b>Mimicry.</b> He can repeat any sentence he has heard. <b>Beak.</b> +4 to hit, 1 piercing. Not meant to fight.', 'He is a talking newspaper courier. If a PC grabs him, he squawks, drops the news and flies off, offended.')
BRINNY = HB('Brinny (Bryan\'s wagon horse)', 'Large beast, unaligned (a Draft Horse that talks)', '<b>Armor Class</b> 10 | <b>Hit Points</b> 19 (3d10+3) | <b>Speed</b> 40 ft.', 'STR 18 (+4), DEX 10 (+0), CON 12 (+1), INT 6 (-2), WIS 11 (+0), CHA 7 (-2). <b>Senses</b> passive Perception 10. <b>Languages</b> Common (homebrew). <b>Challenge</b> 1/4 (50 XP). <b>Hooves.</b> +6 to hit, 2d4+4 bludgeoning.', 'She will not run or fight for Bryan. Flat, bored and sarcastic. She wants oats, an apple and to be done by dinner.')

STATS = sec('appA', 'Appendix A: Stat blocks (2014 Monster Manual)', '''
<p>All numbers come from the 2014 Monster Manual (checked against the 5etools data). XP in brackets is the monster\'s own value. Group multipliers and thresholds for three level-3 PCs: <b>Easy 225, Medium 450, Hard 675</b> (adjusted XP). Multiplier: 1 monster x1, 2 x1.5, 3 to 6 x2.</p>
<h3>Gobbet (homebrew, the kitchen in every house)</h3>''' + GOBBET_BLOCK + '<h4>Gobbet\'s forms</h4>' + table(['Snack', 'Form', 'AC', 'HP', 'Speed', 'What it does'], GOBBET_FORMS)
 + '<h3>Lantern House</h3>' + sb.block('Giant Crab', 'Giant Crab (Sir Pinchley and his Four Cousins)', 'Five of them. Reskin: they flash blue when startled. 125 XP raw, 250 adjusted: Easy.')
 + sb.block('Swarm of Ravens', None, 'Two swarms in the lamp room. They steal shiny things. 100 XP.')
 + sb.block('Giant Eagle', None, 'Fights only if the nest is threatened. 200 XP. Lamp room total: 300 raw, 600 adjusted: Medium.')
 + '<h3>Thimble Cottage</h3>' + sb.block('Flying Sword', 'Flying Sword (the Teaspoon Brigade)', 'Three of them, reskinned as spoons. Describe the longsword as "poking." 150 XP raw, 300 adjusted: Easy.')
 + sb.block('Rust Monster', None, 'For this table, aim the antennae at buckets, nails and spoons unless a player chooses to risk their own gear. 100 XP: Easy.')
 + '<h3>Old Gnarl Treehouse</h3>' + sb.block('Dryad', 'Dryad (Sorrel, friendly NPC)', 'She is a companion and never attacks. Do not fight her.')
 + sb.block('Awakened Shrub', None, 'Two of them follow Sorrel around with rakes. Comedy only.')
 + sb.block('Giant Wasp', None, 'Two of them. If the sting drops a target to 0 HP, treat it as "falls asleep" and wakes when hurt or shaken. 200 XP.')
 + sb.block('Shrieker', None, 'It calls the wasps. 10 XP. Hush it with a blanket.')
 + '<h3>Teahouse</h3>' + sb.block('Pseudodragon', None, 'Treat unconscious from the sting as "falls asleep." 50 XP.')
 + '<h3>Stranded Galleon</h3>' + sb.block('Swarm of Ravens', 'Swarm of Ravens (the parrots)', 'Two of them, reskinned as parrots. 100 XP raw, 150 adjusted: Easy.')
 + sb.block('Giant Octopus', 'Giant Octopus (Old Bilge)', 'The ship\'s lonely pet. 200 XP: Easy. It is in 3-foot water, so difficult terrain for the party.')
 + '<h3>Bryan, Brinny, Squawk and Pocket</h3>' + SQUAWK + BRINNY + sb.block('Spy', 'Spy (Bryan, if he fights)', 'Flees at half HP. 200 XP.')
 + sb.block('Swarm of Insects', 'Swarm of Insects (reskinned as moths)', 'Pairs with the Spy for a Medium fight: 300 raw, 450 adjusted. The moths are mostly scenery.')
 + sb.block('Commoner', 'Commoner (Pocket)', 'Pocket is a scared ten-year-old. Use the chase, not combat.'))

NPCS = sec('appB', 'Appendix B: NPC quick cards', '<p>One line each, for glancing at mid-scene. Full details are in each scene or crawl.</p>' + table(['NPC', 'Role', 'Wants', 'Voice', 'Physical tic'], [
    ['<b>Squawk</b>', 'Gossip pigeon', 'Crumbs and credit', 'Pompous, breathless. "My dear."', 'Fluffs his chest'],
    ['<b>Nosey Nora Notebook</b>', 'Reporter', 'A quote', 'Loud, asks twice', 'Loses the pencil in her hair'],
    ['<b>Judy\'s parents</b> (Katara names them)', 'Shopkeepers, researchers', 'Shop open, Judy safe', 'A corrects the paper; B pulls a book', 'A re-ties ribbon; B pushes up glasses'],
    ['<b>Pocket</b>', 'Book thief, ten', 'Two coppers a book', 'Quick, defensive, "Not me"', 'Pats all his pockets when lying'],
    ['<b>Bryan Listington</b>', 'Agent, the Hawk\'s spy', 'Sell the heroes a house', 'Bright. "A real gem."', 'Adjusts a hat too big'],
    ['<b>Brinny</b>', 'Bryan\'s talking wagon horse', 'Oats, an apple, to be done by dinner', 'Flat and sarcastic. "Wonderful."', 'Sighs, checks the sun like a watch'],
    ['<b>Sir Pinchley</b>', 'Crab leader', 'To be left alone', 'Gruff colonel', 'Raises the chipped claw'],
    ['<b>The giant eagle</b>', 'Nest guardian', 'Her eggs safe', 'Silent', 'Fans a wing'],
    ['<b>The Teaspoon Brigade</b>', 'Gossiping spoons', 'Company', 'Prim, hearty, warm', 'Tilt toward the speaker'],
    ['<b>The rust monster</b>', 'Hungry pet', 'Iron', 'Snuffles, "crunch"', 'Antennae swivel'],
    ['<b>Sorrel the dryad</b>', 'Companion', 'Wasps out, bees safe', 'Dry, bossy. "Mm."', 'Wipes hands on apron'],
    ['<b>Gobbet</b>', 'Pantry creature', 'Snacks', 'Burps, "goo," clucks, "Mamma mia"', 'Pats belly'],
    ['<b>The pseudodragon</b>', 'Teahouse guardian', 'To keep the house', 'Telepathic: "Mine."', 'Tail round a teaspoon'],
    ['<b>The parrots</b>', 'Mimics', 'Company', 'Repeat anything', 'Dive-bomb'],
    ['<b>Old Bilge</b>', 'Giant octopus', 'Fish and company', 'Silent, tentacle taps', 'Curls round shiny things']]))

PUZ = sec('appC', 'Appendix C: Puzzle reference', '''
<h3>Word Lock (the five locks)</h3>
<p>Five-letter word. Six guesses. No penalty for a miss. Mark each guess: <b>gold</b> = right letter, right spot; <b>silver</b> = right letter, wrong spot; <b>dark</b> = not in the word. Hints after guess 3 and 5, or one hint for each passed Investigation check (DC 10), whichever comes first. After guess 6, say the answer plainly or let them keep going. Levi is good at Wordle: let him lead, and let Gabrielle coach quietly. Give each guess a "valid word" check: if they guess a non-word, say "the wheels will not turn."</p>''' + table(['Lock', 'Answer', 'Riddle', 'Hint 1 (after guess 3)', 'Hint 2 (after guess 5)'], [
    ['Lantern House gate', '<b>FLAME</b>', 'I am fed at dusk and starve at dawn. I climb the wall but have no feet. Give me water and I am gone.', 'What does a lighthouse keeper tend all night?', 'It starts with F.'],
    ['Old Gnarl trunk door', '<b>GLADE</b>', 'Where the trees step back and the sun comes in, deer step out to feed. What is this place?', 'A clearing in the forest.', 'It starts with G.'],
    ['Galleon stern hatch', '<b>RUNES</b>', 'What the shipwright cut to keep the sea honest.', 'What are the marks the dwarves carve called?', 'It starts with R.'],
    ['Thimble Cottage front door', '<b>QUILT</b>', 'What a seamstress makes from scraps of every colour.', 'A blanket made of patches.', 'It starts with Q.'],
    ['Teahouse front door', '<b>STEAM</b>', 'It escapes from a kettle and fogs the window.', 'What comes out of a kettle?', 'It starts with S.']]) + '''
<h3>Hidden Objects</h3><p>Show or print the scene and the item list. Eight minutes. They circle what they find. Hints: which part of the room, then a nudge, then point at one. Each scene hides eight things: six room items (one or two of them helper items for the boss fight), a spell scroll and a Potion of Healing. One hint rung per passed Investigation or Perception check (DC 10). Keys for each scene are in the crawls (Lantern chart room, Thimble hall, Gnarl great room, Teahouse lounge, Galleon great cabin) and the Bryan section (six proof items).</p>
<h3>Bryan\'s three claims (no card needed)</h3>
<p>After the boss, Bryan makes three claims and exactly one is false. The players find the lie using clues they already saw.</p>''' + table(['Bryan says', 'True?', 'Evidence'], [
    ['"I never set foot inside any of those houses."', '<b>FALSE</b>', 'The receipt book lists inner rooms. His boots have moth dust. The parrots and the Teaspoon quote him.'],
    ['"The harbor office gave me the keys."', 'True', 'They are real harbor-office keys on a tagged ring.'],
    ['"I have never met the owners."', 'True', 'He invented the owner stories on the slips without ever meeting the real owners. The stories are the lie; this sentence is true.']]) + '''
<h3>Gobbet (the feeding puzzle)</h3><p>See room 4 in any crawl. Eight snack cards, one correct answer (Key Lime Pie), seven funny forms.</p>''')

MAP = sec('appE', 'Appendix E: The Wonder Map (GM)', '''
<p>The map shows where each Wonder is or was. Six dots sit in a ring around one unmarked point. The five listings are in Baldur\'s Gate and are not plotted. A small marker shows Baldur\'s Gate.</p>
<p><b>Dots.</b> The five listing dots plus the Star at the northernmost edge (the North Pole), pre-inked on every copy. The Hawk\'s home is the unmarked middle of the ring. Each dot has a partner opposite it, and the three partner lines cross at that point.</p>''' + table(['Listing', 'Wonder', 'Dot glyph', 'Partner'], [
    ['Lantern House', 'The Horn', 'spiral', 'Cloud-Moored Teahouse (the Song)'],
    ['Thimble Cottage', 'The Vial', 'diamond', 'Stranded Galleon (the Hammer)'],
    ['Old Gnarl Treehouse', 'The Seed', 'triangle', 'The Star'],
    ['Cloud-Moored Teahouse', 'The Song', 'wave', 'Lantern House (the Horn)'],
    ['Stranded Galleon', 'The Hammer', 'cross', 'Thimble Cottage (the Vial)'],
    ['(North Pole)', 'The Star', 'circle with a dot', 'Old Gnarl Treehouse (the Seed)']]) + '''
<p><b>Session 3.</b> Only two pieces are held, so nobody can draw a partner line. A ring starts working when the table holds the piece with its partner mark. Do not explain the pattern. If a player notices dots on opposite sides, say yes.</p>
<p><b>GM only.</b> The unmarked middle is where the first great Wonder broke. The six marks on the Lantern House floor are the same ring with the middle empty. Do not reveal this.</p>
<p><b>Joining the pieces.</b> The ten pieces are jagged and fit like a jigsaw, numbered 1 to 10 on the DM copy. Give the players the Wonder Map print with the unfound pieces fogged, and let them tape each piece in as they find it. A viewer file (wonder-map-viewer.html) shows the DM view with the Hawk\'s home and lines.</p>''')

SHOP = sec('shop', 'Appendix F: Optional shop (5 to 10 minutes)', '''
<p>Use this if the table wants to buy things before or between rooms. Keep it quick. The party has the 10 gp and little else from Session 2, so Judy\'s parents press a small purse into their hands (suggest 30 gp) and say "Spend it on something sensible." Everything here is an item from the Player\'s Handbook price list, or a small homemade item at a silly price.</p>
<h4>Tuppence\'s Traveling Trunk (a peddler\'s cart at the end of Wobble Lane)</h4>''' + npc('Tuppence', None, 'Peddler', 'Customers. Mostly she wants to hear what the party is up to.', 'Cheerful and fast. Never says a price without a story.', 'Taps the lid of her trunk twice before opening it.', 'She is a friend of Squawk. She knows which houses are strange and will not buy anything from Bryan.') + table(['Item', 'Price', 'Why it might help (never required)'], [
    ['Potion of Healing', '50 gp', 'Standard. A bonus action heals 2d4+2; a whole action heals 10.'],
    ['Rope, hempen (50 ft)', '1 gp', 'Climbing, tying, lowering.'],
    ['Torch', '1 cp', 'Light. Smoke for wasps.'],
    ['Hooded lantern', '5 gp', 'Light. Smoke for wasps.'],
    ['Flask of oil', '1 sp', 'A lamp, or a slippery floor.'],
    ['Rations (1 day)', '5 sp', 'Food for a trip. Crackers for parrots.'],
    ['Steel mirror', '5 gp', 'Lantern House: the mirror room.'],
    ['Chalk', '1 cp', 'Marking doors and walls.'],
    ['Bag of nails (small)', '5 cp', 'Thimble Cottage: lure the rust monster.'],
    ['Sugar cubes (a bag)', '1 cp', 'Teahouse: the pseudodragon loves sugar.'],
    ['Dried fish', '1 sp', 'Galleon: Old Bilge is a friend to fish.'],
    ['A jar of honey', '1 sp', 'Treehouse: wasps love honey.'],
    ['Healer\'s kit', '5 gp', 'Mending a sad crab\'s claw (Medicine DC 10).'],
    ['Ribbon, a spool', '1 cp', 'Wrapped and Read approved. Anyone can use it.'],
    ['Whistle', '5 cp', 'Signaling, calling a bird.'],
    ['Marbles (a bag)', '1 cp', 'A tripping hazard, or a toy. Pocket loves them.']]) + '''
<p><b>Rules:</b> keep prices exactly as listed. A pocketful of silly items earns inspiration if it leads to a clever plan. Do not penalize a party that skips the shop.</p>''')

PRINT = sec('print', 'Appendix G: Print checklist and Levi\'s sheets', '''
<p>All files are in <code>props/session-3/</code> in the repo. Print on US Letter. Quantity is per table.</p>''' + table(['File', 'What it is', 'Copies', 'When'], [
    ['Gate-and-Ledger.pdf', 'The newspaper (one page).', '1', 'Scene 1'],
    ['Listing-Cards.pdf', 'Five Listington Properties flyers with the real pictures.', '1 of each', 'Scene 5'],
    ['Bryan-Slips.pdf', 'Bryan\'s five index-card slips (cut apart).', '1 set', 'Scene 5'],
    ['Wonder-Map.pdf', 'Player map, DM map, key (3 pages).', '1 player copy, 1 DM', 'Crawl'],
    ['Puzzle-Deck.pdf', 'Paper backup for the Storybook: five Word Lock sheets, five Hidden Objects scenes (eight items each) plus the wagon, Bryan\'s three claims and Gobbet snack cards (8). Print only the chosen house.', '1 of each', 'Crawl rooms'],
    ['Found-Papers.pdf', 'In-world handouts: keeper\'s log, brass plate, Gran\'s note and sign, captain\'s unfinished letter, receipt book, seed packet, shell, anvil mark, the six marks, the Thimble hall table, and the owners\' letters (Thornwhistles, Captain Quill). Cut the two owner letters apart and hand over only the one for the first house cleared.', '1 of each', 'During the crawl'],
    ['Wonder-Lead-Cards.pdf', 'The six Wonder lead cards.', '1 set', 'Closing beat'],
    ['Table-Props.pdf', 'Welcome Home card, creative moves card and tokens.', '1', 'Close and during fights'],
    ['DM-Table-Card.pdf', 'Three-page DM cheat card: run order with the Trap 2 checkpoint, five houses at a glance, creatures, initiative tracker.', '1 (yours)', 'Whole session'],
    ['Starter-Character-Sheets.pdf', 'How to Play, Creative Moves, Skills in Plain Words, then two pages per class for Levi.', 'Print the one he picks', 'Setup'],
    ['Judy-and-Dormir-Sheets.pdf', 'Level-2 sheets plus the Level 3 card for each.', '1 each', 'Setup'],
    ['Blank-Character-Sheet.pdf', 'A pencil sheet for Katara.', '1', 'Setup']]) + '''
<h4>Levi\'s sheet options (he picks one)</h4>''' + table(['Option', 'Feel', 'First move to show him'], [
    ['Fighter (Champion)', 'Simple and strong. Hit things, wear armor.', 'Attack. Second Wind.'],
    ['Fighter (Battle Master)', 'Tricks and maneuvers.', 'Trip Attack on a crab.'],
    ['Barbarian (Totem Warrior, Eagle)', 'Big hits, tough, fast.', 'Rage, Dash.'],
    ['Rogue', 'Sneaky and clever.', 'Sneak Attack, Cunning Action.'],
    ['Ranger (Beast Master, bird companion)', 'A bird friend and a bow.', 'Command the bird, Speak with Animals.'],
    ['Artificer (Armorer)', 'Gadgets and magic armor.', 'Mending, Detect Magic.']]) + '<p>We will review these sheets together next. Whatever he picks, say yes to the name and look he chooses.</p>')

PARTS = STATS + NPCS + PUZ + MAP + SHOP + PRINT
