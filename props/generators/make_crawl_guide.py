"""Session 3 Crawl Guide (DM only): the five reworked listings, three rooms each.
Run from the repo root: python3 -I props/generators/make_crawl_guide.py
Outputs props/session-3/crawl-guide.html; render with props/generators/render_html_pdf.js.
Creature numbers are the 2014 Monster Manual (checked against the 5etools mirror). Item names are suggestions, check the books."""

CSS = '''@page{size:Letter;margin:.5in}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#111}
body{font:9.6pt/1.35 Georgia,"Times New Roman",serif}
h1{font:800 20pt Georgia,serif;margin:0 0 2px;border-bottom:3px solid #111;padding-bottom:2px}
h2{font:800 10pt system-ui,Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;margin:9px 0 3px;border-bottom:1.5px solid #111;padding-bottom:1px}
h3{font:700 10pt system-ui,Arial,sans-serif;margin:7px 0 2px}
p{margin:2px 0 4px}ul{margin:2px 0 4px 16px;padding:0}li{margin:1px 0}
.sub{font:italic 9.6pt Georgia,serif;color:#333;margin:0 0 4px}
.ra{border-left:3px solid #777;padding:2px 8px;margin:4px 0;font-style:italic;background:#f4f4f4}
table{width:100%;border-collapse:collapse;font-size:8.9pt;margin:3px 0 5px}th{text-align:left;font:700 7.8pt system-ui,Arial,sans-serif;border-bottom:2px solid #111;padding:2px 4px;background:#eee}
td{border-bottom:1px solid #aaa;padding:2px 4px;vertical-align:top}
.pg{page-break-after:always;break-after:page}.pg:last-child{page-break-after:auto}
.tag{display:inline-block;font:700 7.8pt system-ui,Arial,sans-serif;letter-spacing:.06em;border:1.2px solid #111;padding:1px 6px;margin-right:4px;border-radius:3px}
.box{border:1.5px solid #111;padding:4px 8px;margin:5px 0;break-inside:avoid}.box b{font-family:system-ui,Arial,sans-serif}
.two{columns:2;column-gap:18px}.two>*{break-inside:avoid}
.small{font-size:8.6pt}'''


def ra(t):
    return '<div class="ra">%s</div>' % t


def stat(name, line):
    return '<li><b>%s.</b> %s</li>' % (name, line)


COMMON = '''<div class="pg"><h1>Session 3 Crawl Guide (DM only)</h1>
<p class="sub">The five listings, reworked. The party picks one and plays it. The other four wait for later sessions. All five are prepped so any choice works. Level 3, 2014 rules, three PCs (Lyric sits out).</p>

<h2>Every crawl has the same three beats</h2>
<table><tr><th>Room</th><th>What it is</th><th>Reward</th><th>Time</th></tr>
<tr><td><b>1. Puzzle</b></td><td>A Word Lock or a Hidden Objects scene, with a hint ladder.</td><td>First map piece</td><td>10 to 15 min</td></tr>
<tr><td><b>2. Encounter</b></td><td>Different in every listing: a fight, a social scene, a game or a mystery.</td><td>Coins and clues</td><td>15 to 20 min</td></tr>
<tr><td><b>Short rest</b></td><td>"Take an hour." This lines up with the real break.</td><td></td><td>break</td></tr>
<tr><td><b>3. Finale</b></td><td>Talk, trick or fight routes. A small moth detail in every finale.</td><td>Second map piece, the lead, one item, the base</td><td>25 to 30 min</td></tr></table>
<p><b>Map pieces.</b> The first house holds two of the ten jagged Wonder Map pieces, one in room 1 and one in the finale. Nobody can draw a partner line in Session 3. A ring only starts to work when the table holds the piece with its partner mark.</p>
<p><b>Treasure, per listing.</b> About 150 gp spread over the three rooms, and one common or uncommon item in the finale. Bryan's wagon adds about 300 gp and more (see Bryan).</p>
<p><b>Outfitted base.</b> Whichever listing they clear is fully furnished and outfitted: four bedrooms, kitchen, dining, parlor, library, bathrooms, a lit forge, storage and an outdoor space. Nothing to buy. The d4 bless after a long rest at the base stays.</p>
<p><b>Bryan's lie.</b> Every slip carries an "owner says" claim that Bryan made up. Each crawl contains evidence that contradicts it. Let the players find it. Bryan's cover lines are in the Bryan section.</p>

<h2>Puzzle formats (reused)</h2>
<div class="two">
<div class="box"><b>Word Lock.</b> Five-letter fantasy word, six guesses, no penalty for a miss. The DM marks each guess: <b>gold</b> = right letter, right spot. <b>Silver</b> = right letter, wrong spot. <b>Dark</b> = not in the word. After guess 3, give hint 1. After guess 5, give hint 2. After guess 6, say it plainly or let them keep going. Levi is good at Wordle, so let him lead, and let Gabrielle coach quietly.</div>
<div class="box"><b>Hidden Objects.</b> A printed scene and a list of items. The players circle what they find. Five minutes. Hint ladder: which part of the room, then a nudge ("look near the shelf"), then point at one. Each scene has an in-world reason for the search. Generate the art, then check that the list matches what is actually in the picture.</div>
<div class="box"><b>Who's Fibbing.</b> Three NPCs each say two things. Exactly one of the six statements is false. The players find the liar using clues they already saw in the room, not luck. The liar confesses once caught.</div>
<div class="box"><b>Tide clock (Lantern House only).</b> Six boxes. It matters only in the sea cave. See that listing.</div>
</div>
<h2>Creature numbers used below</h2>
<p class="small">Giant crab AC 15, HP 13, claw +3 1d6+1, grapple escape DC 11, 25 XP. Swarm of ravens AC 12, HP 24, beaks +4 2d6 (1d6 at half HP), 50 XP, reach 5 ft. Giant eagle AC 13, HP 26, beak +5 1d6+3 and talons +5 2d6+3, 200 XP. Flying sword AC 17, HP 17, longsword +3 1d8+1, 50 XP. Rust monster AC 14, HP 27, bite +3 1d8+1, 100 XP. Awakened shrub AC 9, HP 10, rake +1 1d4-1, 10 XP. Giant wasp AC 12, HP 13, sting +4 1d6+2 plus DC 11 Con poison 3d6, 100 XP. Shrieker AC 5, HP 13, 10 XP. Blink dog AC 13, HP 22, bite +3 1d6+1, teleport (recharge 4 to 6) 40 ft, 50 XP. Pseudodragon AC 13, HP 7, bite +4 1d4+2, sting +4 1d4+2 plus DC 11 Con poison, 50 XP. Giant octopus AC 11, HP 52, tentacles +5 reach 15 ft 2d6+3 and grapple (escape DC 16), ink cloud, 200 XP. Dryad AC 11, HP 22 (friendly NPC). XP thresholds for three level-3 PCs: Easy 225, Medium 450, Hard 675 (adjusted). Poison that would knock a character out: they fall asleep and nobody dies this session.</p>
</div>'''


def listing(num, name, wonder, shape, shape_line, strip, slip, lie, evidence, pitch, arrive, r1, r2, r3, rewards, base, bastion):
    return ('<div class="pg"><h1>%d. %s</h1><p class="sub"><span class="tag">%s</span><span class="tag">%s</span>%s</p>'
            '<div class="box"><b>Map strip:</b> %s<br><b>Bryan\'s slip:</b> %s<br><b>Bryan\'s pitch:</b> %s<br><b>The lie:</b> %s<br><b>Evidence they can find:</b> %s</div>'
            '<h2>Arriving</h2>%s<h2>Room 1: puzzle (first piece)</h2>%s<h2>Room 2: encounter</h2>%s<h2>Finale (second piece)</h2>%s'
            '<h2>Rewards</h2>%s<h2>The base, fully outfitted</h2>%s<p class="small"><b>Bastion note (level 5, 2024 rules, check the DMG):</b> %s</p></div>'
            % (num, name, wonder, shape, shape_line, strip, slip, pitch, lie, evidence, arrive, r1, r2, r3, rewards, base, bastion))


L1 = listing(
    1, 'The Lantern House', 'The Horn', 'Tide race', ' Forty cliff steps, a gate with a riddle, and the sea coming in.',
    'Anauroch and the Horn dot (a spiral). The six marks on the lamp room floor match it.',
    '"Owner: the harbor authority. Clear the squatters and it is yours." The stamp reads "Authroity."',
    'The harbor authority never owned it.',
    'A brass plate on the Keeper\'s Hall mantel reads "Kept by the Thornwhistle family. Not for sale." The keeper\'s log names them, and the last entry says "they came back" with pages torn out. Katara can catch the misspelled stamp on the slip with Investigation DC 12.',
    '"A lighthouse! Light! Heat! Very romantic. The birds come at no extra charge."',
    ra('Forty rough steps cut into the cliff lead up to a rusted gate. A sign hangs from one hinge: KEEPER WANTED, DO NOT APPLY BEFORE BREAKFAST. You hear gulls and wind, and you smell roses that should not still be blooming.')
    + '<p>Bryan stays at the foot of the stair with the wagon. "I\'ll mind the horse." The horse looks at the sea and does not appear to mind.</p>',
    '<p><b>The Gate Lock (Word Lock: FLAME).</b> The rusted gate has five brass letter wheels on its padlock. On the back of the hanging sign, scratched small: <i>"I am fed at dusk and starve at dawn. I climb the wall but have no feet. Give me water and I am gone."</i> Wheels glow gold for a right letter in place and silver for a right letter elsewhere.</p>'
    '<ul><li><b>Hint 1 (after guess 3):</b> "What does a lighthouse keeper tend all night?"</li><li><b>Hint 2 (after guess 5):</b> "It starts with F."</li><li><b>Answer:</b> FLAME.</li></ul>'
    '<p><b>Reward:</b> the gate swings open and a tin box in the gatehouse holds <b>the first map piece</b> and 20 gp. Rules moment: d20 plus a number against a target (Insight or Investigation on the sign).</p>',
    '<p><b>The Sea Cave (fight with a tide clock).</b> A cellar door opens into a cave that breathes with the tide. Five dog-sized crabs look up from the dock. The biggest has a chipped claw and a great deal of dignity.</p>'
    '<ul>' + stat('Sir Pinchley and his Four Cousins', '5 giant crabs, reskinned as glow-crabs that flash blue when startled. 125 XP raw, 250 adjusted: Easy.')
    + '</ul><p><b>Tide clock (6 boxes).</b> Mark one box at the start of each round from round 2. After round 2 the dock is wet (difficult terrain). After round 4, knee-deep (Athletics DC 10 to move more than 10 ft). At box 6 the water reaches the ledge, Sir Pinchley raises a claw and everyone must stop: a truce until low tide, and a trade. No damage from water.</p>'
    '<ul><li><b>Creative lever:</b> the chipped claw. Fix it (Mending, Cure Wounds, or Medicine DC 10) and Sir Pinchley calls off his cousins.</li><li><b>Light cantrip</b> on a coin lures the crabs off the dock.</li><li><b>Shove</b> a crab into the tide (Athletics contest against its Acrobatics +2). A grabbed crab cannot flee.</li><li><b>Sillier:</b> the crabs clack applause when someone does something clever.</li></ul>'
    '<p>Take 40 gp of pearls from the cave. Short rest here.</p>',
    ra('The lamp room is white and gold. A flame that is not fire burns inside a lens of nested glass rings, with mirrors all around. Two flocks of ravens argue in the rafters, a giant eagle stares from a nest by the window, and dozens of moths hang in the air in neat rows.')
    + '<ul>' + stat('Creatures', '2 swarms of ravens and 1 giant eagle (a mother guarding eggs). 300 XP raw, 600 adjusted: Medium, just under Hard. The eagle fights only if its nest is threatened. The ravens have been stealing shiny things.')
    + '</ul><ul><li><b>Calm route (mirrors).</b> Turn three mirrors so the beam hits the brass sun on the far wall. Warm light makes the birds drowsy. Investigation DC 10 to spot the target. Hints: "the brass sun is shiny," then "the beam goes where the mirror points."</li>'
    '<li><b>Talk route.</b> The eagle understands Common. Persuasion DC 13 with a gift (fish, a safe corner, the shiny things back). A Ranger can use Speak with Animals.</li>'
    '<li><b>Fight route.</b> Faerie Fire on the ravens, Burning Hands on a swarm. The eagle joins if the nest is hit.</li></ul>'
    '<p><b>Moth detail (Clue D).</b> When the room is calm, the moths drift out through the gallery door and the birds settle at once. Ask Katara what she notices.</p>'
    '<p><b>The six marks.</b> Beneath the lens, six small marks in the dust form a ring with an empty middle. Do not explain them. Ask: "What do you think those are?"</p>',
    '<ul><li><b>Piece B:</b> in the ravens\' stash with the stolen shiny things.</li><li><b>Item:</b> Driftglobe (uncommon).</li><li><b>Coins:</b> 90 gp from the stash. Total about 150 gp.</li><li><b>Lead:</b> the six marks and the moths point at the Hawk and the Horn.</li></ul>',
    '<p>Keeper\'s Hall (kitchen, dining for ten), four wedge-shaped bedrooms, two baths, Reading Room, Chart Room, Oil Cellar with a lit forge, Sea Cave with dock and boat, Lamp Room. The Keeper\'s Light keeps it warm and looks brighter from outside when someone is home.</p>',
    'Library or Arcane Study (Reading Room and Chart Room), Smithy (Oil Cellar), Sanctuary or Storehouse (Sea Cave).')

L2 = listing(
    2, 'Thimble Cottage', 'The Vial', 'Cozy mystery', ' Little combat. The house reacts, the spoons gossip, and someone is fibbing.',
    'The Moonshae Isles and the Vial dot (a diamond), plus the compass rose.',
    '"Owner: a retired seamstress, moved to the country."',
    'The owner did not move away. She left in a hurry.',
    'Unopened letters addressed to her pile up on the hall table. The calendar is crossed out up to a Tuesday. Her good scissors hang by the door. The Who\'s Fibbing card exposes the lie.',
    '"Cozy. Tiny. Roomy. Pick two."',
    ra('The cottage is the size of a garden shed, wedged between a cobbler and a chandler. A round window with a flower box looks at you, and a brass bell-pull shaped like a key hangs by the door. Anyone taller than a halfling has to duck. Step over the threshold and the cottage breathes out: the hall lifts and widens, and the inside is a full-sized home.')
    + '<p>Bryan is too tall for the door. He hands over the keys and stays in the lane.</p>',
    '<p><b>The Hall of Coats (Hidden Objects, 4 items).</b> The inner door has four carved animals: a fox, an owl, a hare and a heron. Under each is an empty brass slot. The seamstress built it as a lock for thieves. The four brass tiles are hidden in the hall clutter.</p>'
    '<ul><li><b>Find:</b> fox tile, owl tile, hare tile, heron tile.</li><li><b>Where (DM key):</b> fox under the rug edge, owl on a shelf among the spools, hare in a coat pocket, heron in the umbrella stand.</li><li><b>Plant for later:</b> her good scissors on the hook by the door, the unopened letters and the calendar are drawn into the scene. Do not point at them.</li><li><b>Bonus:</b> a gold button on the hall table (5 gp) and brass-tipped knitting needles in the yarn basket (10 gp).</li></ul>'
    '<p>Rules moment: ability checks. Investigation DC 10 finds a tile fast. Hints: "Which part of the room?" then "Look at the shelf" then point at one.</p>'
    '<p><b>Reward:</b> the door opens. Piece A is in the seamstress\'s pattern envelope on the sewing table, with 30 gp in a tea tin.</p>',
    ra('The kitchen smells of bread and apples, and a long table is laid for tea. Three silver spoons hover over it. When you step in, they all turn to look. One taps the table and another pours.')
    + '<ul>' + stat('The Teaspoon Brigade', '3 flying swords, reskinned as enchanted spoons. 150 XP raw, 300 adjusted: Easy. They want company. They poke the unwelcoming and clink the polite.')
    + '</ul><p><b>Who\'s Fibbing (card 1).</b> Sit and take tea (DC 10 Persuasion or Performance to be welcome). Then ask: "What happened to the owner?" Each spoon makes two statements.</p>'
    '<table><tr><th>Spoon</th><th>Statement</th><th>True?</th></tr>'
    '<tr><td>Teaspoon</td><td>"Madam left on a Tuesday."</td><td>True (calendar).</td></tr>'
    '<tr><td>Teaspoon</td><td>"She took her good scissors with her."</td><td><b>FALSE.</b> They hang by the door.</td></tr>'
    '<tr><td>Dessert Spoon</td><td>"The letters on the hall table are all for her."</td><td>True.</td></tr>'
    '<tr><td>Dessert Spoon</td><td>"The smithy got too loud, so she left."</td><td>True.</td></tr>'
    '<tr><td>Ladle</td><td>"Nobody has come to tea in a month."</td><td>True.</td></tr>'
    '<tr><td>Ladle</td><td>"She always locks the pantry."</td><td>True.</td></tr></table>'
    '<p><b>The confession.</b> Caught, the Teaspoon wobbles: "A man in a big hat pushed a sugar cube through the round window. He said to tell everyone she took her scissors and moved to the country. He never came in. She ran out the back, sneezing dust." The spoons then answer questions freely. Fight route is quick and silly; they clatter to the floor.</p>'
    '<p>Rules moment: social encounter. "You can talk, trick or fight. Which?"</p>',
    ra('The smithy opens off the back garden and the forge is already hot. Something large and rust-colored is chewing a bucket of horseshoes in the corner. It sniffs, sneezes, then wiggles its feelers at your belt buckle.')
    + '<ul>' + stat('Rust monster', '1 creature, 100 XP: Easy. Hungry, not cruel. It eats iron. For this table its antennae only affect buckets and spoons unless a player chooses to risk their own gear.')
    + '</ul><ul><li><b>The trick.</b> A bucket of nails is in the cellar (Investigation DC 10). Lure it into the garden. Animal Handling DC 13 calms it.</li>'
    '<li><b>Levers.</b> Shut it in the cellar with the nail bucket (Athletics DC 13). Leave a trail of nails out the back. Hand it a horseshoe so it ignores Dormir\'s armor for a round. A readied "when it reaches for the nails, I drop the hatch" gets advantage.</li></ul>'
    '<p><b>Moth detail.</b> Moth dust coats the flue. Piece B is tucked in the bellows, where a moth hid it.</p>',
    '<ul><li><b>Piece B:</b> in the bellows.</li><li><b>Item:</b> Clockwork Amulet (common).</li><li><b>Coins:</b> 50 gp in kitchen drawers, 70 gp by the forge. About 150 gp total with the room 1 coins.</li><li><b>Lead:</b> a clock on the mantel stopped at the same minute as a clock in the attic. Under the attic clock sits an empty glass bottle stamped with a diamond, the same diamond as on the map. This points at the Vial. The door that appears behind the pantry on cloudy days is a later hook.</li></ul>',
    '<p>Hall of Coats, Long Kitchen (table seats ten), Great Room with a rug woven as a map of Baldur\'s Gate, Reading Loft, four bedrooms that furnish themselves, two baths, Smithy with a forge, Conservatory, Attic Observatory. Doors adjust to the height of whoever opens them. The cottage never speaks.</p>',
    'Smithy or Workshop (the Smithy), Library (Reading Loft), Garden or Greenhouse (Conservatory).')

L3 = listing(
    3, 'Old Gnarl Treehouse', 'The Seed', 'Ally', ' The dryad travels with them and makes choices with them.',
    'The Sword Coast with a Baldur\'s Gate marker, and a far-southwest dot (a triangle).',
    '"Owner: a wizard who moved away years ago."',
    'Nobody has owned Old Gnarl. The dryad lives there.',
    'The dryad: "I have lived here since it was an acorn. No wizard ever signed for it." Her apron holds the real papers: none.',
    '"Natural light! Natural everything! The plants are included. The wasps are a feature."',
    ra('A great oak stands at the end of Mossy Row, wrapped in a spiral stair, with round windows set in its trunk and a glass crown at the top. Bees drift in and out of a gap near the top. The door is one wooden leaf, carved with leaves. It smells like rain.')
    + '<p>Bryan stays at the foot of the tree. "Bees. I have a condition."</p>',
    '<p><b>The Trunk Door (Word Lock: GLADE).</b> The carved door has five wooden rings with letters. A line is cut into the frame: <i>"Where the trees step back and the sun comes in, deer step out to feed. What is this place?"</i></p>'
    '<ul><li><b>Hint 1 (after guess 3):</b> "A clearing in the forest."</li><li><b>Hint 2 (after guess 5):</b> "It starts with G."</li><li><b>Answer:</b> GLADE.</li></ul>'
    '<p><b>Reward:</b> in a hollow knot beside the door, an acorn-cap pouch holds <b>the first map piece</b> and 20 gp.</p>',
    ra('A woman with bark-brown skin and leaf-green hair looks up from a watering can. "Oh good, tenants. I was starting to think the wasps would win."')
    + '<p><b>Sorrel, the dryad (friendly NPC).</b> She wants the wasps out of the honey room without hurting the bees. Persuasion DC 13, or Nature DC 10 to show the party understands. She is dry, direct and a little bossy. Two awakened shrubs follow her around waving rakes and making small grunting noises.</p>'
    '<p><b>She asks the party to choose how to go up:</b></p><ul><li><b>The spiral stair.</b> Safe and slow. She tells a story on the way and gives each PC 2 goodberries.</li><li><b>The rope bridges.</b> Acrobatics DC 10, or a fall into a net (no damage).</li><li><b>The vine lift.</b> Ask the tree politely (Nature DC 10). Fast, but the wasps notice.</li></ul>'
    '<p>She also asks: "How do you want the wasps out? Smoke, honey, or a polite word with the shrieker?" Their answer sets their tools for the finale. She travels with them and can cast entangle or barkskin if asked politely.</p>'
    '<p><b>If they want a skirmish:</b> the two awakened shrubs "test" the party by rushing at them with rakes. 20 XP, harmless.</p>',
    ra('The honey room is amber and sticky and smells like a candy shop. Something shrieks when you step in, a long high wail from a bulb on a stalk. Two fat wasps the size of hounds turn toward the noise.')
    + '<ul>' + stat('Creatures', '2 giant wasps and 1 shrieker. 210 XP raw, 420 adjusted: Easy to Medium.')
    + '</ul><ul><li><b>Calm route.</b> Smoke the nest (Burning Hands, or a lantern). Lure the wasps with a dish of honey (Nature DC 10). Hush the shrieker with a blanket (Stealth or Sleight of Hand DC 10).</li><li><b>Dryad route.</b> Sorrel entangles the wasps. She can charm the bees but not the wasps.</li><li><b>Fight route.</b> Quick. Poison makes them fall asleep.</li><li><b>Levers.</b> Shove or grab a wasp to keep it from the shrieker (they are Medium, so it works).</li></ul>'
    '<p><b>Moth detail.</b> Moths circle the honey, drawn to the amber light. Piece B is stuck in the honeycomb.</p>',
    '<ul><li><b>Piece B:</b> in the honeycomb.</li><li><b>Item:</b> Pot of Awakening (common).</li><li><b>Coins:</b> 130 gp from old pouches in the hive, plus the 20 gp from room 1. About 150 gp. A jar of honey that does not run out.</li><li><b>Lead:</b> a seed packet in Sorrel\'s apron, marked with a hand-drawn map of a grove that regrows overnight. This points at the Seed.</li></ul>',
    '<p>Root Hall, Hearth Kitchen, Dining Deck for eight, Great Room, four bedroom pods on four platforms, a bath with a copper tub in a knothole and a rain-barrel shower, Crown Library, Honey Room, Workshop with a lit forge. Sorrel keeps a hammock in a tree and says she was here first.</p>',
    'Garden or Sanctuary (Crown Library and the grounds), Library, Workshop or Smithy.')

L4 = listing(
    4, 'The Cloud-Moored Teahouse', 'The Song', 'Chain of games', ' A feeding puzzle with a monster that turns into what it eats. The cloud drifts a little more each room.',
    'The Star dot at the top (a circle with a dot), the Song dot on the southern coast (a wave), and the unmarked middle of the map.',
    '"Owner: a tea merchant tired of the wind."',
    'The owner did not give it up. She is away and meant to come back.',
    'A note pinned in the kitchen, in the owner\'s hand: "Back at the full moon. Mind the pot. Do not sell!" ',
    '"Views! Floats! No neighbors! The kettle whistles all by itself."',
    ra('A giant porcelain teapot floats above Baldur\'s Gate harbor, tied by silver ropes to a berth. Its spout puffs a thick white cloud that wraps the whole house. A rope ladder hangs from the cloud\'s edge. Wind chimes ring thin and silver.')
    + '<p>The cloud is thin today. Bryan stays on the pier: "The harbormaster won\'t let wagons out here. And I get dizzy."</p>',
    '<p><b>The Steam Valve (Hidden Objects, 6 items).</b> The cloud is thin and the house is sinking an inch a minute. The spout\'s steam valve has lost six brass fittings, and they are scattered around the cluttered lounge among cushions, cups and teaspoons. Put them back and the spout breathes again.</p>'
    '<ul><li><b>Find:</b> valve wheel, pressure gauge, cork stopper, washer ring, whistle cap, steam knob.</li><li><b>Where (DM key):</b> wheel under a cushion, gauge in a teacup, stopper in the sugar bowl, washer ring on a hook of spoons, whistle cap behind a chair, knob on the windowsill.</li></ul>'
    '<p>If they take too long the Landing bumps the harbor wall with a harmless thump. Do not make it a penalty. Hints: "Which part of the room?" then "Check the table" then point at one.</p>'
    '<p><b>Reward:</b> when the valve is whole, a torn piece of paper that a moth stuffed into the spout pops out on a rush of cloud. That is <b>the first map piece</b>.</p>',
    ra('A narrow pantry runs back from the lounge. A small round door with limes carved around it has a keyhole and no key. A round, jelly-bellied creature in a bib sits in front of it, looking hopeful. A cart in the middle holds eight covered dishes.')
    + '<p><b>Gobbet</b> turns into whatever it eats. It swipes a snack from the cart on odd rounds (d8). The right snack, <b>Key Lime Pie</b>, turns it into a brass key that opens the round door. Every form has 6 to 24 HP and is knocked out, not killed, at 0 HP. Full stat block and forms are in the companion.</p>'
    '<table><tr><th>Snack</th><th>Form</th><th>Notes</th></tr>'
    '<tr><td>Barley soup</td><td>Weak Baby</td><td>AC 8, HP 6. Bonk +1 for 1. Wail.</td></tr>'
    '<tr><td>Pizza</td><td>Mamma Mia</td><td>AC 12, HP 14. Meatball +4, 1d6+2. Hints once.</td></tr>'
    '<tr><td>Roast chicken</td><td>Chicken</td><td>AC 11, HP 12. Two pecks +4, 1d4+2. Chases.</td></tr>'
    '<tr><td>Cheese</td><td>Mouse</td><td>AC 13, HP 6. Nibble +3, 1d4. Weak.</td></tr>'
    '<tr><td>Honey</td><td>Honey Bear</td><td>AC 13, HP 24. Claw +5, 2d6+2, sticky. Hug (escape DC 12). Strong.</td></tr>'
    '<tr><td>Hot pepper</td><td>Spark Sneezer</td><td>AC 11, HP 14. Sneeze cone 2d6 fire (Dex DC 12). Wind-up 3d6.</td></tr>'
    '<tr><td>Cake</td><td>Birthday Bouncer</td><td>AC 13, HP 18. Slam +5, 1d8+3. Confetti blinds (Con DC 12).</td></tr>'
    '<tr><td><b>Key Lime Pie</b></td><td><b>The Key</b></td><td>Tiny brass key. Opens the round door.</td></tr></table>'
    '<ul><li><b>Steer it:</b> Feed It (adjacent, action, no roll), Rig the Snack (Sleight of Hand DC 12 within 10 ft of the cart: the named snack is next), Lullaby (DC 10 puts the current form to sleep).</li>'
    '<li><b>Clue ladder:</b> lime-carved door frame and a pie tin with lime rind, then Gran\'s sign ("The little door wants a KEY"), then the pizza hint, then you.</li></ul>'
    '<p>40 gp in the teapots. No other reward.</p>',
    ra('The kitchen smells of burnt sugar. A blue dragon the size of a housecat sits on a pile of sugar cubes and teaspoons, wings half out, looking suspicious. A voice in your head says, "Mine."')
    + '<ul>' + stat('Pseudodragon', '1 creature, 50 XP: Easy. Telepathic. It thinks the teahouse and everything in it is its treasure.') + '</ul>'
    '<ul><li><b>Social route.</b> Insight DC 10 shows it is lonely. Persuasion DC 13 with a gift (a new teaspoon, a sugar cube). It can stay as the house\'s guardian. </li><li><b>Fight route.</b> Quick and silly. Its sting makes a character fall asleep.</li></ul>'
    '<p><b>Moth detail.</b> A moth wing scrap lies in the sugar hoard. Piece B is under the sugar cubes.</p>',
    '<ul><li><b>Piece B:</b> under the sugar hoard.</li><li><b>Item:</b> Cloak of Billowing (common).</li><li><b>Coins:</b> 40 gp from teapots, 70 gp from the hoard, 20 gp from room 1. About 150 gp.</li><li><b>Lead:</b> a tide chart on the wall and a spiral shell on the windowsill. Held to the ear it plays a long, low song from the deep sea. This points at the Song.</li></ul>',
    '<p>Landing, Lounge, Kettle Kitchen, Tea Table for eight, four hammock bedrooms, bath with a cloud steam room, Cloud Garden, Spout Forge on the Spout Deck, Lid Loft library with a telescope. It floats, so it can move to a new berth if the party wants.</p>',
    'Library (Lid Loft), Garden (Cloud Garden), Smithy (Spout Forge).')

L5 = listing(
    5, 'The Stranded Galleon', 'The Hammer', 'A ship that talks back', ' Deck by deck, with a crew that repeats everything it hears.',
    'The eastern lands and the Hammer dot (a cross).',
    '"Owner: a retired sea captain. Free if you clear the crew."',
    'The captain never retired. He is at sea.',
    'An unfinished letter on the captain\'s desk: "Back by midsummer. Keep the Gull ready." His coat hangs on its hook. The parrots call "Captain! Captain!" and repeat Bryan\'s lines, which proves Bryan has been aboard.',
    '"Own a ship. Skip the sea. I get seasick even on land."',
    ra('A three-masted galleon sits tilted on the cliff top, held by anchor chains driven into the rock. A gangplank runs out over the edge to nothing. The sails hang like old laundry, and something up in the rigging screams "PIECES OF EIGHT!"')
    + '<p>Bryan stays at the foot of the gangplank with the wagon. "I\'ll mind the horse. Ships make me queasy."</p>',
    '<p><b>The Cabin Lock (Word Lock: RUNES).</b> The great cabin door has five stone slots with dwarven runes. Dormir can read them: each rune is a letter. A line is carved above: <i>"What the shipwright cut to keep the sea honest."</i> This is the Amberspire script, so it is Gabrielle\'s spotlight and Levi can help guess.</p>'
    '<ul><li><b>Hint 1 (after guess 3):</b> "What are the marks the dwarves carve called?"</li><li><b>Hint 2 (after guess 5):</b> "It starts with R."</li><li><b>Answer:</b> RUNES.</li></ul>'
    '<p><b>Reward:</b> the door opens. The chart chest holds <b>the first map piece</b> and 20 gp. The captain\'s coat and the unfinished letter are here too.</p>',
    ra('The main deck is a tangle of rope and sunlight. Parrots hang in the rigging, bright and loud. As you step on, one of them says in a man\'s cheerful voice, "I\'ll mind the horse!" Another shrieks, "A real gem!"')
    + '<ul>' + stat('The crew', '2 swarms of ravens, reskinned as parrots. 100 XP raw, 150 adjusted: Easy. They mob anyone who climbs the rigging.') + '</ul>'
    '<p><b>The clue.</b> If the table listens, one parrot says, "Two pieces! Guarded! SEND THE HEROES!" (hold this line until the end of the crawl) in Bryan\'s voice. Let Katara put that together. It is a very direct clue, so you may prefer to let the parrots say only the first two lines until the finale.</p>'
    '<ul><li><b>Calm route.</b> Crackers from the galley and Animal Handling DC 12. A Ranger can use Speak with Animals to get a straight answer.</li><li><b>Fight route.</b> Burning Hands, Faerie Fire. Each swarm has 24 HP.</li><li><b>Sillier:</b> a parrot learns a PC\'s catchphrase and repeats it at the worst time.</li></ul>'
    '<p>40 gp in the galley biscuit barrel. Short rest here.</p>',
    ra('The hold is dark and wet, and the water sloshes at your knees. A crack in the hull opens onto a tide pool, and something large and orange-brown watches from it with one big eye. Near the keel, an anvil with a dwarven mark gleams under the dripping lamps.')
    + '<ul>' + stat('Old Bilge', 'a giant octopus, the ship\'s lonely pet. 200 XP: Easy. Tentacles reach 15 ft and grab (escape DC 16). Ink cloud once.') + '</ul>'
    '<ul><li><b>Friend route.</b> Animal Handling DC 13 with a gift of fish from the galley, or Speak with Animals. A grabbed octopus can be soothed.</li><li><b>Trick route.</b> Lure it back to the tide pool, or shut a hatch so it cannot reach the party (Athletics DC 13).</li><li><b>Fight route.</b> It is in 3-foot water (difficult terrain for the party). It ink-clouds and retreats at half HP.</li><li><b>Shove or grab</b> is the lesson here: let Levi try a Grab contest on a tentacle.</li></ul>'
    '<p><b>Moth detail.</b> Old Bilge clutches a moth-wing scrap. Piece B is in its den among shiny things. The anvil\'s maker\'s mark is Amberspire, and Dormir recognizes it.</p>',
    '<ul><li><b>Piece B:</b> in the octopus\'s den.</li><li><b>Item:</b> Cap of Water Breathing (uncommon).</li><li><b>Coins:</b> 40 gp in the biscuit barrel, 90 gp in the den, plus 20 gp from room 1. About 150 gp.</li><li><b>Lead:</b> the Amberspire maker\'s mark on the anvil. This points at the Hammer.</li></ul>',
    '<p>Main Deck with a hanging herb garden, Great Cabin (table for ten), Galley, four cabins, two baths, Crow\'s Nest and Chart Room, Hold for storage, Shipwright\'s Forge in the hold with a lit forge and a dwarf-made anvil. The Stubborn Gull sailed up a storm tide and will not go back down.</p>',
    'Armory or Barrack (Great Cabin and cabins), Smithy (Shipwright\'s Forge), Storehouse (Hold).')

BRYAN = '''<div class="pg"><h1>Bryan and the Wagon</h1>
<p class="sub">Bryan is one of the Hawk's moths and a paid spy. He never enters a listing, which is why he needs the party.</p>
<h2>His slips and lies</h2>
<table><tr><th>Listing</th><th>What the slip says</th><th>What exposes it</th></tr>
<tr><td>Lantern House</td><td>Harbor authority owns it. Stamp misspelled "Authroity."</td><td>Brass plate and the keeper's log.</td></tr>
<tr><td>Thimble Cottage</td><td>A retired seamstress moved to the country.</td><td>Letters, calendar, scissors, the Teaspoon.</td></tr>
<tr><td>Old Gnarl Treehouse</td><td>A wizard moved away years ago.</td><td>Sorrel, who has been there since it was an acorn.</td></tr>
<tr><td>Cloud-Moored Teahouse</td><td>A tea merchant tired of the wind.</td><td>The note pinned in the kitchen. The pseudodragon.</td></tr>
<tr><td>Stranded Galleon</td><td>A retired sea captain.</td><td>The unfinished letter. The parrots.</td></tr></table>
<h2>Bryan's cover lines</h2>
<ul><li>"The deed passed through the harbor office. I only deal with the agent."</li><li>"Paperwork mix-up. It happens. A real gem still."</li><li>"I will have the owner send a note. Tomorrow. First thing."</li><li>If challenged by a kid: "Families. They change their minds."</li></ul>
<h2>The wagon: three visits</h2>
<table><tr><th>Visit</th><th>What they see</th><th>Check</th></tr>
<tr><td>Arrival</td><td>A cart marked "Listington Properties," a calm horse, crates tied with string and tagged.</td><td>None.</td></tr>
<tr><td>After room 1 or the break</td><td>Tags name addresses the party has not visited, so Bryan has been inside the outer rooms of all five.</td><td>Investigation DC 12.</td></tr>
<tr><td>After the finale</td><td>A moth-stamped coin in the horse's feedbag, dust on the seat, a hatbox of spare hats, a lock stamped with a small moth.</td><td>Perception or Investigation DC 13.</td></tr></table>
<h2>The wagon search (Hidden Objects, 6 items of proof)</h2>
<ul><li><b>Find:</b> the hat with an antennae sleeve, a moth-stamped coin, Bryan's receipt book, a moth luggage tag on the big crate, a little corked bottle of grey powder (far left, low), his smoky lantern with five tally marks (upper right).</li><li><b>Optional prizes:</b> crystals 5 gp, silver spoons 10 gp, astrolabe 20 gp.</li><li><b>Reason:</b> they need proof before he can talk his way out.</li><li><b>The receipt book</b> lists all five addresses with notes like "inner rooms, two pieces, guarded."</li></ul>
<h2>The confrontation (after the finale)</h2>
<p>Bryan arrives to "congratulate" them and asks for "the paperwork" (the map pieces). Who's Fibbing card 2: he makes three claims, and one contradicts the receipt book. "I never set foot inside any of those houses." "The harbor office gave me the keys." "I have never met the owners." Three outcomes, and more than one may happen:</p>
<ul><li><b>A. Unmask.</b> He bargains. Greedy, not cruel, and he can be flipped into a double agent who feeds the Hawk false reports.</li><li><b>B. Chase.</b> He bolts down Wobble Lane. Athletics, Acrobatics or Stealth.</li><li><b>C. Fight.</b> A Spy (CR 1, 200 XP) plus one swarm of insects reskinned as moths (CR 1/2, 100 XP): 300 raw, 450 adjusted, Medium. He flees at half HP. Check the numbers against the SRD before you run it.</li></ul>
<p>If he escapes, the Hawk learns what the party knows.</p>
<h2>The wagon hoard (finale reward)</h2>
<p>Tagged goods from all five listings (about 36 gp each), 120 gp of moth-stamped coins, a Bag of Holding, 2 Potions of Healing, a 1st-level scroll (Feather Fall), the receipt book. About 300 gp total plus the items. The draft horse needs a name. That book points the party at the other four listings.</p>
</div>'''

TIME = '''<div class="pg"><h1>Table timing and spotlight</h1>
<table><tr><th>Time</th><th>Beat</th></tr>
<tr><td>0:00 to 0:10</td><td>Sheets and setup</td></tr><tr><td>0:10 to 0:15</td><td>Previously, opening monologue, Katara describes the shop</td></tr>
<tr><td>0:15 to 0:35</td><td>Levi's entrance, Squawk's news and the Ledger, Pocket and the chase</td></tr><tr><td>0:35 to 0:45</td><td>Dormir and the Starsilver, the crowd</td></tr>
<tr><td>0:45 to 0:55</td><td>The family huddle</td></tr><tr><td>0:55 to 1:05</td><td>Bryan and the slips</td></tr>
<tr><td>1:05 to 1:40</td><td>Crawl: rooms 1 and 2</td></tr><tr><td>1:40 to 1:55</td><td>Break (short rest in the fiction)</td></tr>
<tr><td>1:55 to 2:25</td><td>Finale</td></tr><tr><td>2:25 to 2:45</td><td>Bryan at the gate</td></tr><tr><td>2:45 to 3:00</td><td>Claiming the base and the parents' crate</td></tr></table>
<p><b>If it runs long:</b> shorten the crowd beat, make the huddle the offer alone, shorten room 2 to a quick skirmish, or skip the wagon search and let the receipt book speak for itself.</p>
<h2>Spotlight cues for Levi</h2>
<table><tr><th>Class</th><th>Good moments</th></tr>
<tr><td>Barbarian (Eagle)</td><td>Shifting the heavy valve wheel, the crab shove, a big Rage hit.</td></tr>
<tr><td>Fighter</td><td>Front-line fights, Trip Attack on the crabs, a Grab on Old Bilge.</td></tr>
<tr><td>Rogue</td><td>Hidden Objects, a Sneak Attack on a wasp.</td></tr>
<tr><td>Ranger</td><td>Speak with Animals: eagle, parrots, octopus, blink dogs, pseudodragon.</td></tr>
<tr><td>Artificer</td><td>Mending on Sir Pinchley's claw, Detect Magic on the spoons.</td></tr></table>
<h2>Built</h2><ul><li>The companion (sessions/session-3-companion.html) holds every scene, stat block and branch. This guide is the short version.</li><li>Print: Puzzle-Deck.pdf, Bryan-Slips.pdf, Found-Papers.pdf, Listing-Cards.pdf.</li></ul></div>'''


def build():
    body = COMMON + L1 + L2 + L3 + L4 + L5 + BRYAN + TIME
    return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Session 3 Crawl Guide</title><style>' + CSS + '</style></head><body>' + body + '</body></html>'


if __name__ == '__main__':
    open('props/session-3/crawl-guide.html', 'w').write(build())
    print('ok')
