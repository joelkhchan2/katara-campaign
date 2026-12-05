"""The five crawls in the five-room structure (replaces the old L1 to L5)."""
from h import *
from p2 import listing_head
import traps as TR
import papers as PA


def T(h, n):
    return TR.trap_html(TR.TRAPS[h][n - 1], n)


def LT(h):
    L = TR.LOOT[h]
    return ('<h4>Hidden in the clutter: a spell scroll and a Potion of Healing (8 things in all)</h4><ul><li><b>%s</b>, %s. A first-level cleric spell, so Dormir can cast it. Anyone else can only read it if the spell is on their class list.</li><li><b>Potion of Healing</b>, %s.</li></ul>' % (L['scroll'], L['scroll_where'], L['potion_where']))

ART = 'https://claude.ai/artifact/'
POT = ART + 'SMhV1RkwfjUe134YC7Zqd6'
LOCKS = ART + '7fBHUHP7mxPRHot6iCEqNM'
HOBJ = ART + 'TAiAUgJajDsgyizfnjZnBu'
POTLINK = '<a href="%s" target="_blank" rel="noopener">Feed Gobbet</a>' % POT


def room(n, title, mins, body):
    return '<h3>Room %s: %s <span class="tag">%s</span></h3>' % (n, title, mins) + body


def layout(rows):
    return '<h4>Layout (numbered rooms)</h4>' + table(['#', 'Room', 'What happens'], rows)


def flavor(rows):
    return '<h4>Flavor rooms (optional, no encounter)</h4><p>Let them wander. Each is part of the outfitted base, and some hold a little treasure.</p>' + table(['Room', 'What is there', 'Treasure'], rows)


def gobbet_room(house, read_aloud, cart_note, extra=''):
    return (read(read_aloud) + '<p><b>Gobbet</b> (the pantry creature, same rules in every house). It turns into whatever it eats. The right snack is <b>Key Lime Pie</b>, which turns it into the key to the main bedroom. ' + cart_note + '</p>'
            '<p><b>Run it in short mode:</b> Gobbet changes only when someone feeds it. Use the ' + POTLINK + ' page: the players pick a dish, drop it in the pot, and feed Gobbet. Full rules, stat block and the eight forms are in Appendix A.</p>'
            '<ul><li><b>Clue ladder:</b> the boss door is carved with limes. A pie tin with lime rind is in the pantry. Katara can match the rind to the carvings (Nature or Investigation DC 10). Mamma Mia, if they fed pizza, says "Feed-a me the lime!" Then you: "What kind of pie has a door thing in its name?"</li>'
            '<li><b>Never a fight.</b> At 0 HP Gobbet naps and can be fed again. Lullaby (DC 10) puts the current form to sleep.</li>' + extra + '</ul>')


def boss(n_title, read_aloud, body):
    return room(5, n_title, '25 to 30 min', '<p><b>Locked.</b> The door has a small keyhole and limes carved around the frame. Let them take a <b>short rest</b> before they open it.</p>' + read(read_aloud) + body)


INTRO = sec('crawls', '7. The five crawls (the party picks one)', '''
<p>Only the chosen house is played. The other four are prepped so any pick works. Every house has the <b>same five-room structure</b>, a floor plan with numbered rooms, and four optional flavor rooms.</p>''' + table(['#', 'Room', 'What it is', 'Time'], [
    ['1', 'Front door', 'A Word Lock. The Word Locks page has FLAME, GLADE, RUNES, QUILT and STEAM.', '5 min'],
    ['2', 'First room', 'The first encounter. Different in every house: a fight, a skirmish or a social scene.', '10 min'],
    ['Trap 1', 'On the way to room 2', 'A saving throw. Each house teaches two different abilities.', '3 min'],
    ['3', 'Hidden Objects room', 'Eight hidden things: six room items (with the <b>helper item</b> for the boss fight), a spell scroll and a Potion of Healing. One hint rung per passed Investigation or Perception check (DC 10).', '8 min'],
    ['Trap 2', 'On the way to room 4', 'A second saving throw, a different ability.', '3 min'],
    ['4', 'Kitchen: Gobbet', 'Feed Gobbet the right snack and it becomes the key to room 5.', '10 min'],
    ['Short rest', 'Before room 5', 'Lines up with the real break.', 'break'],
    ['5', 'Main bedroom (locked)', 'The boss fight. Needs the key. Afterward: both map pieces, then Bryan.', '25 to 30 min']]) + '''
<p><b>How it flows.</b> Room 1 opens the house. Rooms 2, 3 and 4 can be explored in any order, and the flavor rooms any time. Room 5 stays locked until Gobbet becomes the key. After the boss they find <b>both map pieces</b> in the bedroom. Then Bryan arrives for his "paperwork".</p>
<p><b>Floor plans.</b> Each house has a numbered floor plan (an image, see the print list). Show the player version as they explore. Rooms 1 to 5 are numbered, and A to D are the flavor rooms.</p>
<p><b>Map pieces.</b> Whichever house the party clears first holds the same two pieces, both in the boss room. They need not touch. See the Wonder Map Reveal in the Interactive tools box. Nobody can draw a partner line in Session 3.</p>
<p><b>Treasure.</b> About 150 gp in coins over the five rooms plus the flavor rooms, a spell scroll and a Potion of Healing in every Hidden Objects room, one item from the house, and a few small finds. Bryan\'s wagon adds about 300 gp and more.</p>
<p><b>Bryan\'s lie.</b> Every slip carries an "owner says" claim Bryan made up. Each house has plain evidence that contradicts it. Let the players find it. If they do not connect it, the receipt book does later.</p>
<p><b>Who owns it (only one is theirs).</b> Bryan\'s slips lie in every case: the owners did not "move away". They were driven out or are hiding from the Hawk\'s moths. Clear the <b>first</b> house and its owner reaches them with a gift of the house, for a reason that fits only that house. At every <b>later</b> house the owner comes home and gives a reward instead of the house, plus a <b>guest key</b> (a room for a night and a meal, not a home). The d4 bless only works at the base. If the table clears two houses in one session, the second owner simply returns in the wrap-up.</p>
<p><b>Outfitted base.</b> Whichever house they clear is fully furnished: four bedrooms, kitchen, dining, parlor, library, baths, a lit forge, storage and outdoor space. Nothing to buy. Ask each player where in the house their wish from Scene 4 lives.</p>
<p><b>Moth detail.</b> Every house has a small sign the Hawk\'s moths were here. Do not explain it. Ask: "What do you notice?"</p>
<p><b>Motive format.</b> Every creature has a motive, what it wants, and what ends it by a social, physical or other route. Every fight has 3 or 4 props the players can use.</p>''')

# ---------------------------------------------------------------- 1. Lantern House
L1 = sec('c1', '7.1 The Lantern House', img('A1-The-Lantern-House', 'The Lantern House, 1 Gull Stair, Harbor Cliffs') + listing_head([
    ['Wonder', 'The Horn (the Hawk has it). Map dot: a spiral.'],
    ["Bryan's lie", 'The harbor authority owns it. (The stamp reads "Authroity.")'],
    ['The truth', 'The Thornwhistle family kept the light for generations. They left in a hurry when the moths came.'],
    ['Evidence', 'The brass plate over the mantel ("Kept by the Thornwhistle family. Not for sale.") and the keeper\'s log, both in the kitchen.'],
    ['Shape', 'A tide race, then a lamp room full of birds and moths.']]) + layout([
    ['1', 'Cliff gate', 'Word Lock FLAME at the top of the forty-step stair.'],
    ['2', 'Dock hall', 'Sir Pinchley and four glow-crabs. Tide clock.'],
    ['3', 'Chart Room', 'Hidden Objects. Helper item: the signal mirror.'],
    ['4', 'Kitchen (Keeper\'s Hall)', 'Gobbet. The plate and the log are here.'],
    ['5', 'Keeper\'s quarters under the lamp (locked)', 'The giant eagle, two raven swarms and the moth cages.'],
    ['A to D', 'Flavor rooms', 'Cellar store, reading nook, bath, oil cellar with a lit forge.']])
 + room(1, 'The Cliff Gate (Word Lock: FLAME)', '5 min', read('A rusted iron gate stands at the top of forty stone steps. A brass padlock with five turning wheels hangs on it. A hanging sign swings beside it. Gulls wheel overhead and a very old fish smell drifts up from the rocks.') + '<p>Open the <a href="' + LOCKS + '" target="_blank" rel="noopener">Word Locks</a> page. The sign (print the Keeper\'s Sign) reads: <i>I am fed at dusk and starve at dawn. I climb the wall but have no feet. Give me water and I am gone.</i> Hints: "What does a lighthouse keeper tend all night?" Then "It starts with F." Then FLAME.</p><p><b>Reward:</b> the gate swings open. A tin box in the gatehouse holds 20 gp and a note that the lamp room is sealed.</p>')
 + T('lantern', 1) + room(2, 'The Dock Hall: Sir Pinchley and his cousins (a fight with a tide clock)', '10 to 15 min', read('At the bottom of the steps the cave breathes with the tide. A wooden dock runs along one wall, and five dog-sized crabs look up at you with soft blue light in their shells. The biggest one has a chipped claw and a great deal of dignity.')
 + npc('Sir Pinchley and his Four Cousins', 'E5-Sir-Pinchley', '5 giant crabs (glow-crabs)', 'To be left alone. The dock is theirs.', 'A deep, grumpy voice, like a retired colonel. Claws click for emphasis. His cousins echo him.', 'Raises the chipped claw to ask for quiet and holds it there.', 'The Thornwhistles used to feed the crabs scraps. They miss the family.')
 + '''<p>5 giant crabs. 125 XP raw, 250 adjusted: Easy. Stat block in Appendix A (they flash blue when startled).</p>
<p><b>Motive.</b> The moths dusted the crabs\' shells, and every footstep sounds like an intruder. Sir Pinchley promised the Thornwhistles he would hold the dock until they came back, and he takes "winged" visitors for the ones who drove them out. <b>What he wants:</b> proof the party is not the winged ones. <b>What ends it.</b> <b>Social:</b> mend the claw (Mending, Cure Wounds or Medicine DC 10), or tell him honestly why they are here (Persuasion DC 12). <b>Physical:</b> two cousins fall and the rest retreat, or he asks for terms at half HP. <b>Other:</b> the round 7 tide truce, or a fish thrown to the far ledge.</p>''' + table(['When', 'Tide clock (mark one box each round from round 2)'], [['Round 2', 'The dock is wet. Difficult terrain.'], ['Round 4', 'Knee-deep. Athletics DC 10 to move more than 10 ft.'], ['Round 7', 'The water reaches the ledge. Sir Pinchley raises a claw and everyone must stop. A truce until low tide. No damage from water.']])
 + '<h4>Props</h4><ul><li><b>Light on a coin</b> lures the crabs off the dock.</li><li><b>Shove a crab into the tide</b> (Athletics contest against its Acrobatics +2). A grabbed crab cannot flee.</li><li><b>Fish on the ledge.</b> One cousin goes after it.</li><li><b>The crabs clack applause</b> when someone does something clever.</li></ul><p><b>Rewards:</b> 40 gp of pearls on the dock.</p>')
 + room(3, 'The Chart Room (Hidden Objects, 8 items)', '8 min', img('I1-Lantern-Chart-Room', 'Print or show this scene. Items: signal mirror, brass compass, spyglass, ship in a bottle, conch shell, ribbon-tied map, rolled scroll with a red seal, small red potion bottle.') + '<p>Run it from the Storybook room 3 page (tap the picture). Hint ladder: "Which part of the room?" "Look at the table." Point at one. Investigation DC 10 finds one quickly.</p><p><b>Reward: the signal mirror (helper item).</b> In room 5 it can bounce the lamp beam. Plus 30 gp in the biscuit tin.</p>')
 + LT('lantern') + T('lantern', 2) + room(4, 'The Kitchen: the Keeper\'s Hall (Gobbet)', '10 min', gobbet_room('Lantern', 'A round kitchen with a black stove and a table for ten. A brass plate hangs over the mantel, and a leather logbook lies open on a desk. In the pantry a soft, round, jelly-bellied creature in a bib looks hopeful at a cart of eight covered dishes.', 'A pie tin with lime rind sits on the pantry shelf.', '<li><b>Evidence.</b> Read the plate and the log (print the Keeper\'s Log). Ask Katara: "Who does that sound like?" It contradicts Bryan\'s "harbor authority."</li>'))
 + boss('Room 5: The Keeper\'s Quarters under the Lamp (boss)', 'The keeper\'s bedroom sits just under the lamp, white and gold. A flame that is not fire burns inside a lens of nested glass rings, with mirrors all around the room. Two flocks of ravens argue in the rafters, a giant eagle stares from a nest by the window, and dozens of moths sit in glass cages hanging in neat rows.',
   npc('The giant eagle', 'E12-The-Giant-Eagle', 'Nest guardian', 'To keep her eggs safe.', 'Silent. She understands Common and Auran. She answers with eyes and wing positions.', 'Tilts her head and fans one wing toward whatever she is threatened by.', 'She nested here because the lamp is warm. The ravens bother her but she has not fought them.') + '''
<p>2 raven swarms and 1 giant eagle. 300 XP raw, 600 adjusted: Medium, just under Hard. The eagle fights only if her nest is threatened.</p>
<p><b>Motives (nobody is guarding the lamp).</b> The eagle lives here for the warm lamp and safe eggs. The ravens hoard here because the lens and the brass sun are the shiniest things for miles, and each flock thinks the room is theirs. They have begun pecking at the eggs. The moth dust has made everyone short-tempered, and the moths in the cages watch for the Hawk. <b>What ends it.</b> <b>Social:</b> Persuasion DC 13 with a gift, or Speak with Animals. <b>Physical:</b> halve a swarm and the other flock flees (the eagle joins if the nest is hit). <b>Other:</b> a shiny trade, or dark shutters long enough that the ravens roost.</p>
<h4>Props</h4><ul><li><b>The signal mirror</b> (from room 3) swings the lens beam where you want it without the check.</li><li><b>The lens beam.</b> A rolling mirror stand, an action to swing (DC 10). 5 ft wide, 30 ft line. Con DC 12 or blinded until the end of its next turn. It hits friends too.</li><li><b>The shutter cord.</b> An action to pull (DC 10). The room goes dark. Everyone without darkvision has disadvantage on attack rolls. The ravens settle.</li><li><b>Shiny toss.</b> One raven swarm chases it and has disadvantage on attacks until the end of its next turn.</li><li><b>The moth cages.</b> AC 10, 1 HP each. Breaking one drops a 10-ft heavily obscured cloud of dust for a minute.</li></ul>
<p><b>The six marks.</b> Beneath the lens, six small marks in the dust form a ring with an empty middle: a spiral, a diamond, a triangle, a wavy line, a cross, a circle with a dot. Ask: "What do you think those are?" (Print the Six Marks.)</p>
<p><b>Moth detail.</b> When the room is calm, the moths drift out through the gallery door and the birds settle at once. Ask Katara what she notices.</p>
<p><b>The map pieces.</b> The first is under the eagle\'s nest lining. The second is in the ravens\' stash with a foil seal. Reveal both in the Wonder Map Reveal. Then Bryan arrives.</p>''')
 + flavor([['A. Cellar store', 'Barrels of salt fish and a waxed emergency kit under the boat seat.', 'Spell scroll (Cure Wounds, 1st level). Dormir can cast it. Others cannot.'], ['B. Reading nook', 'A spiral stair and a desk of charts.', 'Driftglobe (uncommon) on the desk.'], ['C. Bath', 'A copper tub that stays warm. Nothing hidden.', 'None'], ['D. Oil cellar', 'A lit forge and a lamp-oil still.', '50 gp in the till.']])
 + '<h3>Owner and gift</h3><p>The Thornwhistle family. <b>If it is the first house:</b> a gull lands on the wagon with a letter: they cannot return and want the light kept by people who answered. Hand it over as a handout (the text is below, and on the Storybook). <b>If it is a later house:</b> they return by boat, and give a spell scroll of Feather Fall and a guest key to the oil cellar.</p>' + PA.as_handout('thornwhistle')
 + '<p><b>Spotlight.</b> Katara: the log, the plate and the six marks. Gabrielle: Light on a coin and Cure Wounds on the claw. Levi: Grab or Shove a crab, swinging the lens stand, and his book if it is birds or puzzles.</p>'
 + '<p class="small"><b>Bastion note (level 5, check the DMG):</b> Library or Arcane Study, Smithy, Sanctuary or Storehouse.</p>' + branch([
    ['They skip the riddle and break the gate', 'Strength DC 15, loud. The ravens wake. Start room 2 with the ravens circling overhead.'],
    ['They befriend Sir Pinchley', 'He becomes the base\'s guard. His cousins carry the party\'s boat.'],
    ['They wait for low tide', 'Say yes. Skip the clock.'],
    ['They attack the eagle', 'She is not evil. Roll a few rounds, then the ravens panic and scatter. "You did not have to."']]))

# ---------------------------------------------------------------- 2. Thimble Cottage
L2 = sec('c2', '7.2 Thimble Cottage', img('A4-Thimble-Cottage', 'Thimble Cottage, 9 Thimble Lane') + listing_head([
    ['Wonder', 'The Vial (the Hawk has it). Map dot: a diamond.'],
    ["Bryan's lie", 'A retired seamstress moved to the country.'],
    ['The truth', 'Meredith Thimble did not move away. She fled out the back, sneezing dust, when a man in a big hat pushed sugar through the round window for the spoons. She is at her sister\'s across the river.'],
    ['Evidence', 'Unopened letters addressed to her on the hall table. The calendar is crossed out to a Tuesday. Her good scissors still hang on the wall hook. The Teaspoon confesses if asked kindly.'],
    ['Shape', 'Almost no combat until the boss. The house reacts and the spoons gossip.']]) + layout([
    ['1', 'Front door', 'Word Lock QUILT on a round cottage door.'],
    ['2', 'Dining room', 'The Teaspoon Brigade at a laid tea table.'],
    ['3', 'Hall of Coats and sewing room', 'Hidden Objects. Helper item: the lodestone.'],
    ['4', 'Long Kitchen', 'Gobbet.'],
    ['5', 'Main bedroom (locked)', 'Biscuit the rust monster, nesting in the smith\'s iron bed.'],
    ['A to D', 'Flavor rooms', 'Conservatory, reading loft, bath, smithy.']])
 + room(1, 'The Front Door (Word Lock: QUILT)', '5 min', read('The cottage is the size of a garden shed, wedged between a cobbler and a chandler. A round window with a patchwork curtain looks at you. Across the door, five brass thimbles turn on little spindles. Step inside and the cottage breathes out: the hall lifts and widens into a full-sized home.') + '<p><a href="' + LOCKS + '" target="_blank" rel="noopener">Word Locks</a> page, answer QUILT. A card pinned beside the door: <i>What a seamstress makes from scraps of every colour.</i> Hints: "A blanket made of patches." Then "It starts with Q." Then QUILT.</p><p>Bryan is too tall for the door. He hands over the keys and stays in the lane. "I\'ll mind the lane."</p><p><b>Reward:</b> the door opens, and 20 gp in a tea tin by the door.</p>')
 + T('thimble', 1) + room(2, 'The Dining Room: the Teaspoon Brigade', '10 min', read('A long table is laid for tea. Three silver spoons hover over it. When you step in, they all turn to look. One taps the table and another pours.')
 + npc('The Teaspoon Brigade', 'E10-The-Teaspoon-Brigade', '3 flying swords reskinned as spoons', 'Company. They have been lonely and frightened since the owner left.', 'The Teaspoon is prim and fussy. The Dessert Spoon is hearty. The Ladle speaks slowly and warmly. All "talk" by tapping, clinking and pouring. Say what they mean aloud.', 'They tilt toward whoever speaks, like listening heads.', 'A man in a big hat pushed a sugar cube through the round window and told the Teaspoon to say one false thing. It feels awful.')
 + '''<p>3 flying swords. 150 XP raw, 300 adjusted: Easy. They poke the unwelcoming and clink the polite.</p>
<p><b>Motive.</b> Madam left in a hurry and has not come back. The spoons are lonely and frightened, and the Teaspoon lied because of a sugar cube. <b>What they want:</b> company, and for Madam to come home. <b>What ends it.</b> <b>Social:</b> take tea and be kind (Persuasion or Performance DC 10). The Teaspoon confesses: "A man in a big hat pushed a sugar cube through the round window. He said to tell everyone she took her scissors and moved to the country. He never came in. She ran out the back, sneezing dust." <b>Physical:</b> two spoons fall and the third drops to the floor and sulks. <b>Other:</b> the sugar bowl, below.</p>
<h4>Props</h4><ul><li><b>The teapot.</b> An action to pour. One spoon is distracted for a round (disadvantage on its attacks).</li><li><b>The sugar bowl.</b> Offer it. The spoons ignore attackers while it is on the table.</li><li><b>The tablecloth.</b> Pull it (Dex DC 12) and the tea set crashes. The spoons rush to catch it.</li></ul>
<p>The fight route is quick and silly. The owner is sad later.</p>''')
 + room(3, 'The Hall of Coats and Sewing Room (Hidden Objects, 8 items)', '8 min', img('I2-Thimble-Hall-of-Coats', 'Print or show this scene. Items: lodestone on a string, brass thimble, button tin, tape measure, tomato pincushion, red thread, rolled scroll with a red seal, small red potion bottle.') + '<p>Run it from the Storybook room 3 page (tap the picture). Plant the evidence: the scissors on the wall hook, the letters and the crossed-out calendar are in the picture. Do not point at them. Hints: "Which part of the room?" "Check the coat pockets."</p><p><b>Reward: the lodestone (helper item).</b> Plus 30 gp from a button tin and a gold button (5 gp).</p>')
 + LT('thimble') + T('thimble', 2) + room(4, 'The Long Kitchen (Gobbet)', '10 min', gobbet_room('Thimble', 'The kitchen smells of bread and apples, and a big stove glows. A round, jelly-bellied creature in a bib sits in front of a pantry door, looking hopeful at a little cart with eight covered dishes.', 'The pantry has a heavy lock. A pie tin with lime rind sits on a shelf.'))
 + boss('Room 5: The Main Bedroom (boss: Biscuit the rust monster)', 'The bedroom is quiet and warm, with a patchwork quilt on an old iron bed. Horseshoes and nails are scattered over a tool chest. Something large and rust-colored is chewing a bucket in the corner. It sniffs, sneezes, then wiggles its feelers at your belt buckle.',
   npc('The rust monster (Biscuit)', 'E13-The-Rust-Monster', 'Hungry creature', 'Iron. It has been hungry since the owner left.', 'Snuffles, sneezes, a wet crunching sound. Says "crunch" in a very sad voice.', 'Antennae swivel toward every bit of metal in the room.', 'It was a pet of Meredith Thimble\'s late husband the smith. A leather collar reads "Biscuit". It is not cruel.') + '''
<p>1 rust monster, 100 XP: Easy. For this table its antennae only eat what is offered: buckets, horseshoes, nails and anything a player holds out. Dormir may risk a piece of her own armor for a reward (the collar hides a small pouch of silver). Nobody loses gear by surprise. <b>Bump it up</b> by letting the three spoons join it.</p>
<p><b>Motive.</b> Biscuit has had nothing but old horseshoes since the smith died and Meredith left, and the moth dust in the flue makes it sneeze and panic. <b>What it wants:</b> iron, and someone to feed it. <b>What ends it.</b> <b>Social:</b> Animal Handling DC 13, or its name from the collar. <b>Physical:</b> half HP and it flees to the cellar. <b>Other:</b> the nail bucket, the cellar hatch or the lodestone.</p>
<h4>Props</h4><ul><li><b>The lodestone</b> (from room 3). Swing it on its string and Biscuit\'s antennae follow it. Disadvantage on its attacks until the end of its next turn.</li><li><b>The bellows.</b> An action to work them: a sooty, heavily obscured 10-ft cloud for a minute.</li><li><b>The quench trough.</b> Biscuit will not step into water. A line of splashed water keeps it back.</li><li><b>The cellar hatch.</b> A readied drop has advantage. A nail bucket in the cellar (Investigation DC 10) lures it in.</li></ul>
<p><b>Moth detail.</b> Moth dust coats the flue. <b>The map pieces:</b> the first is in the seamstress\'s pattern envelope by the bed. The second is tucked in the quilt where a moth hid it. Then Bryan arrives.</p>''')
 + flavor([['A. Conservatory', 'Glass walls and sleepy ferns.', '2 Potions of Healing in a watering can.'], ['B. Reading loft', 'A ladder and a shelf of pattern books.', 'None'], ['C. Bath', 'A claw-foot tub.', 'None'], ['D. Smithy', 'A forge opening on the garden.', 'Clockwork Amulet (common), 70 gp by the forge.']])
 + '<h3>Owner and gift</h3><p>Meredith Thimble. <b>If it is the first house:</b> she comes to tea in the wrap-up. She says the dust and the smithy are too much for one old woman, and the spoons need company more than she needs the house. She keeps one guest room. <b>If it is a later house:</b> she comes home and gives each PC a patched traveling cloak with a hidden pocket and a guest key to her pantry door.</p>'
 + '<p><b>Lead:</b> a clock on the mantel stopped at the same minute as a clock in the attic. Under the attic clock sits an empty glass bottle stamped with a diamond. This points at the Vial.</p>'
 + '<p><b>Spotlight.</b> Katara: the planted evidence and the confession. Gabrielle: the smithy and the armor choice. Levi: tea with the spoons, the nail bucket and the lodestone.</p>'
 + '<p class="small"><b>Bastion note:</b> Smithy or Workshop, Library, Garden or Greenhouse.</p>' + branch([
    ['They never notice the scissors', 'The Ladle blurts, "She would never leave without her scissors!"'],
    ['They attack the spoons', 'Quick and silly. The stove goes out.'],
    ['They hurt Biscuit', 'It flees to the cellar sneezing. Meredith is sad later.']]))

# ---------------------------------------------------------------- 3. Old Gnarl
L3 = sec('c3', '7.3 Old Gnarl Treehouse', img('A3-Old-Gnarl-Treehouse', 'Old Gnarl Treehouse, end of Mossy Row') + listing_head([
    ['Wonder', 'The Seed (location unknown). Map dot: a triangle.'],
    ["Bryan's lie", 'A wizard owned it and moved away years ago.'],
    ['The truth', 'Nobody owns Old Gnarl. Sorrel the dryad has lived in it since it was an acorn.'],
    ['Evidence', 'Sorrel: "I have lived here since it was an acorn. No wizard ever signed for it." Her apron holds the only papers: none.'],
    ['Shape', 'An ally crawl. Sorrel travels with them and helps them make choices.']]) + layout([
    ['1', 'Trunk door', 'Word Lock GLADE.'],
    ['2', 'Root Hall', 'Sorrel (social) and the shrubs\' skirmish.'],
    ['3', 'Great Room', 'Hidden Objects. Helper items: the bee smoker and the wool blanket.'],
    ['4', 'Hearth Kitchen', 'Gobbet.'],
    ['5', 'Crown bedroom (locked)', 'Two giant wasps and a shrieker in a honey room.'],
    ['A to D', 'Flavor rooms', 'Branch library, workshop, bath, bedroom pod.']])
 + room(1, 'The Trunk Door (Word Lock: GLADE)', '5 min', read('A great oak stands at the end of Mossy Row, wrapped in a spiral stair, with round windows set in its trunk and a glass crown at the top. Bees drift in and out near the top. The door is one wooden leaf carved with leaves, with five turning wooden rings. It smells like rain.') + '<p>Bryan stays at the foot of the tree. "Bees. I have a condition." <a href="' + LOCKS + '" target="_blank" rel="noopener">Word Locks</a>, answer GLADE. A line cut in the frame: <i>Where the trees step back and the sun comes in, deer step out to feed. What is this place?</i> Hints: "A clearing in the forest." Then "It starts with G."</p><p><b>Reward:</b> an acorn-cap pouch in a hollow knot beside the door holds 20 gp.</p>')
 + T('gnarl', 1) + room(2, 'The Root Hall: Sorrel the dryad (social, with a skirmish)', '10 min', read('A woman with bark-brown skin and leaf-green hair looks up from a watering can. "Oh good, tenants. I was starting to think the wasps would win."')
 + npc('Sorrel the dryad', 'E6-Sorrel-the-Dryad', 'Friendly NPC (companion)', 'The wasps out of the honey room, but not hurt. She is worried about the bees.', 'Dry, direct and a little bossy. She says "Mm" before every opinion. She calls the party "tenants" until she likes them.', 'Wipes her hands on her apron, which is full of seed packets.', 'She knows the moths came with the winged stranger. She has a seed packet with a map of a grove. She will show it at the end.', '<p><b>Companion rules.</b> She travels with them and can cast entangle or barkskin if asked politely. She never attacks. If a player wants to play her, say no.</p>')
 + '''<p>Persuasion DC 13 or Nature DC 10 shows the party understands her worry. Two awakened shrubs follow her with rakes and make small grunts. <b>The skirmish:</b> the shrubs "test" the party by rushing at them with rakes. 20 XP, harmless. She asks how they want the wasps out: smoke, honey, or a polite word with the shrieker. Their answer sets their tools for the boss.</p>
<p><b>Motive.</b> Sorrel wants a household that will mind the bees, and the shrubs want to help. <b>What ends it.</b> <b>Social:</b> win her trust. <b>Physical:</b> the shrubs are harmless, so a few rounds. <b>Other:</b> hand her a seed packet.</p>''')
 + room(3, 'The Great Room (Hidden Objects, 8 items)', '8 min', img('I3-Gnarl-Great-Room', 'Print or show this scene. Items: bee smoker, wool blanket, beekeeper\'s hat, honey dipper, jar of honey, acorn-cap teacup, rolled scroll with a red seal, small red potion bottle.') + '<p>Run it from the Storybook room 3 page (tap the picture). Hints: "Which part of the room?" "Look by the hearth."</p><p><b>Reward: the bee smoker and the wool blanket (helper items).</b> Plus 30 gp in the honey jar and the honey jar itself (a jar that does not run out).</p>')
 + LT('gnarl') + T('gnarl', 2) + room(4, 'The Hearth Kitchen (Gobbet)', '10 min', gobbet_room('Gnarl', 'A warm kitchen carved into the trunk, a stove and a long table of acorn-cap bowls. A soft, round creature in a bib sits by the pantry door, hopeful, next to a little cart of eight covered dishes.', 'A pie tin with lime rind sits by the bowls.'))
 + boss('Room 5: The Crown Bedroom, the honey room (boss)', 'The honey room is amber and sticky and smells like a candy shop. Golden comb covers every wall under the glass roof. Something shrieks when you step in, a long high wail from a bulb on a stalk. Two fat wasps the size of hounds turn toward the noise.',
   '''<p>2 giant wasps and 1 shrieker. 210 XP raw, 420 adjusted: Easy to Medium.</p>
<p><b>Motive.</b> The moths dusted the honey room, so the wasps defend the dusted honey and Sorrel\'s bees are scared of them. The shrieker screams at light and noise and calls the wasps. <b>What they want:</b> the honey left alone and quiet. <b>What ends it.</b> <b>Social:</b> Sorrel asks politely, or the party hushes the shrieker (blanket, DC 10). <b>Physical:</b> a wasp at 0 HP falls asleep, and the other flees. <b>Other:</b> a honey dish lure, or smoke.</p>
<h4>Props</h4><ul><li><b>The bee smoker</b> (from room 3). An action: a heavily obscured 10-ft cloud, and the wasps have disadvantage on attacks in it.</li><li><b>The wool blanket</b> (from room 3). Throw it over the shrieker to hush it (Stealth or Sleight of Hand DC 10).</li><li><b>Honey dish toss.</b> One wasp chases it and has disadvantage until the end of its next turn.</li><li><b>The sticky floor.</b> The rim is difficult terrain.</li><li><b>The awakened shrubs.</b> One can shove a wasp with its rake.</li></ul>
<p><b>Moth detail.</b> Moths circle the honey, drawn to the amber light. <b>The map pieces:</b> the first is stuck in the honeycomb, the second is in an acorn-cap pouch hanging by the bed. Then Bryan arrives.</p>''')
 + flavor([['A. Branch library', 'Books on beekeeping, a reading chair and a globe.', 'Pot of Awakening (common): a sleepy sprout that wakes if its owner is in danger.'], ['B. Workshop', 'A lit forge and old hive tools.', '60 gp of old pouches.'], ['C. Bath', 'A copper tub in a knothole and a rain-barrel shower.', 'None'], ['D. Bedroom pod', 'A hammock on a side platform.', '2 goodberries in a pillow.']])
 + '<h3>Owner and gift</h3><p>Nobody owns Old Gnarl, so Sorrel is the owner. <b>If it is the first house:</b> she says "Mm, you are tenants now" and takes the party in. She keeps her hammock and a share of the honey. <b>If it is a later house:</b> Sorrel keeps the home. The party gets goodberries, a jar of honey and a knothole door as a guest key.</p>'
 + '<p><b>Lead:</b> a seed packet in Sorrel\'s apron marked with a hand-drawn map of a grove that regrows overnight. This points at the Seed.</p><p><b>Spotlight.</b> Katara: the seed packet map and the wizard lie. Gabrielle: Light on the amber honey. Levi: the blanket for the shrieker and the smoker.</p>'
 + '<p class="small"><b>Bastion note:</b> Garden or Sanctuary, Library, Workshop or Smithy.</p>' + branch([
    ['They refuse Sorrel\'s help', 'She says "Mm" and goes back to her watering. She shows up at the boss anyway, annoyed.'],
    ['They want to hurt the wasps', 'Sorrel asks them not to kill. Say yes. The wasps sleep.'],
    ['They skip the stairs', 'They can climb the trunk (Athletics DC 12). Sorrel shouts instructions from below.']]))

# ---------------------------------------------------------------- 4. Teahouse
L4 = sec('c4', '7.4 The Cloud-Moored Teahouse', img('A2-The-Cloud-Moored-Teahouse', 'The Cloud-Moored Teahouse, Berth 12') + listing_head([
    ['Wonder', 'The Song (the deep sea). Map dot: a wave.'],
    ["Bryan's lie", 'A tea merchant tired of the wind gave it up.'],
    ['The truth', 'The owner, Gran, left to visit a sick friend and meant to come back. She did not give it up.'],
    ['Evidence', 'A note pinned in the kitchen in Gran\'s hand: "Back at the full moon. Mind the pot. Do not sell!"'],
    ['Shape', 'Playful. The cloud drifts a little more in each room.']]) + layout([
    ['1', 'Front door', 'Word Lock STEAM at the top of the rope ladder.'],
    ['2', 'Landing', 'Two blink dogs, reskinned as playful cloud pups.'],
    ['3', 'Lounge', 'Hidden Objects (steam valve parts). Helper item: a spare valve.'],
    ['4', 'Kitchen (belly of the pot)', 'Gobbet. Gran\'s note is pinned here.'],
    ['5', 'Lid bedroom (locked)', 'The pseudodragon on a hoard of sugar cubes and spoons.'],
    ['A to D', 'Flavor rooms', 'Cloud garden, lid loft library, steam bath, spout forge.']])
 + room(1, 'The Front Door (Word Lock: STEAM)', '5 min', read('A giant porcelain teapot floats above Baldur\'s Gate harbor, tied by silver ropes to a berth. Its spout puffs a thick white cloud. A rope ladder hangs from the cloud. At the top, a round white door has five brass dials like little whistles. Wind chimes ring thin and silver.') + '<p>Bryan stays on the pier: "The harbormaster won\'t let wagons out here. And I get dizzy." <a href="' + LOCKS + '" target="_blank" rel="noopener">Word Locks</a>, answer STEAM. A line on the door: <i>It escapes from a kettle and fogs the window.</i> Hints: "What comes out of a kettle?" Then "It starts with S."</p><p><b>Reward:</b> the door opens, and 20 gp in a teapot by the door.</p>')
 + T('teahouse', 1) + room(2, 'The Landing: the cloud pups (blink dogs)', '8 to 10 min', read('The landing is a small round hall wrapped in soft cloud. Two blue-grey dogs with long ears stare at you, one winks out in a puff of sparkles and appears on the coat rack.')
 + npc('The cloud pups (blink dogs)', 'E11-The-Blink-Dogs', '2 blink dogs, reskinned', 'To play, and for the cloud to stop making them dizzy.', 'Yips and barks. They "talk" by tilting heads and bamfing. Say what they mean aloud.', 'They bamf and reappear a few feet away, tail wagging.', 'They are Gran\'s pets. The moths scrambled them, so now they hide when they hear a stranger.') + '''
<p>2 blink dogs. 100 XP raw, 150 adjusted: Easy. They blink away rather than fight hard.</p>
<p><b>Motive.</b> Gran left, the moths scrambled them, and they are scared and lonely. <b>What they want:</b> play and a familiar smell. <b>What ends it.</b> <b>Social:</b> a scratch behind the ears (Animal Handling DC 10), or Gran\'s name. <b>Physical:</b> they blink away at half HP. <b>Other:</b> toss a ball of yarn or a teaspoon, and they chase it.</p>
<h4>Props</h4><ul><li><b>A teaspoon or yarn ball.</b> Toss it and one dog chases it, with disadvantage on its attacks.</li><li><b>The cloud.</b> Dex DC 10 to stay oriented, or lose a step.</li><li><b>The coat rack.</b> A dog on top is out of reach until it blinks down.</li></ul>''')
 + room(3, 'The Lounge (Hidden Objects, 8 items)', '8 min', img('I5-Teahouse-Lounge', 'Print or show this scene. Items: valve wheel, pressure gauge, cork stopper, washer ring, whistle cap, steam knob, rolled scroll with a red seal, small red potion bottle.') + '<p>Run it from the Storybook room 3 page (tap the picture). The steam valve has lost six fittings. Put them back and the spout breathes again. Optional finds: a silver teaspoon (5 gp) and a small brass candle lantern (10 gp). Hints: "Which part of the room?" "Check the table."</p><p><b>Reward: a spare valve (helper item)</b> that vents the lid room\'s cloud. The house rises an inch and the chimes ring.</p>')
 + LT('teahouse') + T('teahouse', 2) + room(4, 'The Kitchen: the belly of the pot (Gobbet)', '10 min', gobbet_room('Teahouse', 'The kitchen is the inside of the giant teapot, curved white walls with blue flowers and a pantry beyond. A round, soft creature in a bib sits in front of a pantry door with limes carved all around the frame, looking hopeful at a cart of eight covered dishes.', 'A sign in Gran\'s hand: "GOBBET\'S MEALS. He becomes what he eats. The little door wants a KEY. Be kind to him." Gran\'s note is pinned here too.'))
 + boss('Room 5: The Lid Bedroom (boss: the pseudodragon)', 'The kitchen\'s stair leads up into the lid of the pot. The bedroom smells of burnt sugar. A blue dragon the size of a housecat sits on a pile of sugar cubes and teaspoons, wings half out, looking suspicious. A voice in your head says, "Mine."',
   npc('The pseudodragon', 'E7-The-Pseudodragon', 'The teahouse\'s guardian', 'To keep the teahouse and everything in it. It thinks they are all its treasure.', 'Telepathic. Short, proud thoughts: "Mine." "Sugar." "Go away." "...Stay?"', 'Wings half open, tail curled around a teaspoon.', 'It has been alone since Gran left. It is lonely and does not want to admit it.') + '''
<p>1 pseudodragon, 50 XP: Easy. <b>Bump it up</b> with a swarm of insects reskinned as sugar moths (100 XP): 150 raw, 225 adjusted, Easy.</p>
<p><b>Motive.</b> Gran left, and it decided the teahouse and everything in it is its treasure. It will not admit it is lonely. <b>What it wants:</b> to keep what is its own, and for someone to stay. <b>What ends it.</b> <b>Social:</b> Insight DC 10, then Persuasion DC 13 with a gift (a new teaspoon, a sugar cube). <b>Physical:</b> half HP and it flees to the hoard. <b>Other:</b> a teaspoon trade, or Gran\'s name. It only stings if grabbed or cornered (Con DC 11, poisoned for an hour; unconscious if the save fails by 5 or more, and it wakes after a minute). A Lullaby (DC 10) calms it.</p>
<h4>Props</h4><ul><li><b>The sugar hoard.</b> A thrown cube pulls it off the pile for a round (disadvantage on its attacks).</li><li><b>The spare valve</b> (from room 3). Vent the cloud: the room clears and the pseudodragon cannot hide in the fog.</li><li><b>The tea trolley.</b> Roll it across the room as a rolling distraction.</li></ul>
<p><b>Moth detail.</b> A moth wing scrap lies in the sugar hoard. <b>The map pieces:</b> the first is under the sugar cubes, the second is in the lid hinge. Then Bryan arrives.</p>''')
 + flavor([['A. Cloud garden', 'Herbs in teacups on the spout deck.', 'Cloak of Billowing (common).'], ['B. Lid loft library', 'A telescope and a tide chart on the wall.', 'A spiral shell on the windowsill that plays a song from the deep sea (the lead).'], ['C. Steam bath', 'A cloud steam room.', 'None'], ['D. Spout forge', 'A small forge on the spout deck.', '70 gp from the hoard of teaspoons.']])
 + '<h3>Owner and gift</h3><p>Gran. Her note says "Do not sell!", so she cannot give it away. <b>If it is the first house:</b> she arrives by balloon at the full moon (tonight, in the wrap-up). She is too old for the cloud, and she asks the party to keep it "on loan" until she is back. She keeps her old room. <b>If it is a later house:</b> it is hers again. She gives a tea blend for each PC (a minor boon of your choice) and a guest key.</p>'
 + '<p><b>Spotlight.</b> Katara: the food cards and Gran\'s sign. Gabrielle: the lead shell and the hoard. Levi: Lullaby and the pseudodragon, especially if his book is about dragons.</p>'
 + '<p class="small"><b>Bastion note:</b> Library, Garden, Smithy. It floats, so it can move to a new berth.</p>' + branch([
    ['They never fix the valve', 'The house drifts down slowly and the Landing bumps the harbor wall. It is fine.'],
    ['They befriend the pseudodragon first', 'It gives them the hoard and Gran\'s secret: "Back at the full moon."']]))

# ---------------------------------------------------------------- 5. Galleon
L5 = sec('c5', '7.5 The Stranded Galleon', img('A5-The-Stranded-Galleon', 'The Stranded Galleon, Capstan Point') + listing_head([
    ['Wonder', 'The Hammer (deep under a mountain forge). Map dot: a cross.'],
    ["Bryan's lie", 'A retired sea captain. Free if you clear the crew.'],
    ['The truth', 'Captain Hollis Quill never retired. He sailed out in the skiff and is alive, stranded on an island across the sea with a damaged boat. The ship has been waiting for him.'],
    ['Evidence', 'An unfinished letter on the captain\'s desk: "Back by midsummer. Keep the Gull ready." His coat hangs on its hook. The parrots repeat Bryan\'s lines, which proves Bryan has been aboard.'],
    ['Shape', 'Deck by deck, with a crew that repeats everything it hears.']]) + layout([
    ['1', 'Gangplank and stern hatch', 'Word Lock RUNES.'],
    ['2', 'Main deck', 'The parrots (two raven swarms, reskinned).'],
    ['3', 'Great cabin', 'Hidden Objects. Helper item: the rope with a grappling hook.'],
    ['4', 'Galley', 'Gobbet.'],
    ['5', 'Captain\'s cabin (locked, flooded)', 'Old Bilge the giant octopus.'],
    ['A to D', 'Flavor rooms', 'Crow\'s nest, hold, crew bunks, shipwright\'s forge.']])
 + room(1, 'The Gangplank and the Hatch (Word Lock: RUNES)', '5 min', read('A three-masted galleon sits tilted on the cliff top, held by anchor chains driven into the rock. A gangplank runs out over the edge. The sails hang like old laundry, and something up in the rigging screams "PIECES OF EIGHT!" At the stern, a hatch door has five stone slots, each holding a dwarven rune.') + '<p>Bryan stays at the foot of the gangplank with the wagon. "I\'ll mind the horse. Ships make me queasy." <a href="' + LOCKS + '" target="_blank" rel="noopener">Word Locks</a>, answer RUNES. <b>Dormir can read them:</b> each rune is a letter (the Amberspire script, Gabrielle\'s spotlight). A line carved above: <i>What the shipwright cut to keep the sea honest.</i> Hints: "What are the marks the dwarves carve called?" Then "It starts with R."</p><p><b>Reward:</b> the hatch opens, and 20 gp in a boot beside it.</p>')
 + T('galleon', 1) + room(2, 'The Main Deck: the parrots', '10 min', read('The main deck is a tangle of rope and sunlight. Bright, loud parrots hang in the rigging. As you step on, one of them says in a man\'s cheerful voice, "I\'ll mind the horse!" Another shrieks, "A real gem!"')
 + npc('The parrots', 'E9-The-Parrots', '2 swarms of ravens (reskinned)', 'Company. They have repeated whatever they hear for months.', 'They mimic the last voice they heard, loudly and badly. A parrot learns a PC\'s catchphrase and repeats it at the worst time.', 'Dive-bomb and flap whenever anyone climbs the rigging.', 'They have heard Bryan many times: "Two pieces! Guarded! SEND THE HEROES!" in his own voice. Let Katara put that together. Hold the third line until the end of the crawl. Early on they say only "I\'ll mind the horse!" and "A real gem!".') + '''
<p>2 swarms of ravens (as parrots). 100 XP raw, 150 adjusted: Easy. Each swarm has 24 HP.</p>
<p><b>Motive.</b> The captain left months ago, and the parrots repeat whatever they hear because nobody else answers. <b>What they want:</b> company. <b>What ends it.</b> <b>Social:</b> crackers and Animal Handling DC 12, or Speak with Animals for a straight answer. <b>Physical:</b> a swarm at half HP scatters. <b>Other:</b> ring the ship\'s bell. They repeat the sound and settle.</p>
<h4>Props</h4><ul><li><b>The crackers.</b> Toss them. A swarm chases them and has disadvantage on attacks until the end of its next turn.</li><li><b>The rigging.</b> Swing across (Acrobatics DC 10) to reach a swarm or dodge it.</li><li><b>The ship\'s bell.</b> An action to ring it. The parrots echo it and calm for a round.</li></ul>''')
 + room(3, 'The Great Cabin (Hidden Objects, 8 items)', '8 min', img('I4-Galleon-Great-Cabin', 'Print or show this scene. Items: rope with hook, sextant, hourglass, tankard, parrot feather, brass bell, rolled scroll with a red seal, small red potion bottle.') + '<p>Run it from the Storybook room 3 page (tap the picture). The captain\'s coat and the unfinished letter are in the picture (plant the evidence). Hints: "Which part of the room?" "Look at the table."</p><p><b>Reward: the rope with a grappling hook (helper item).</b> Plus 30 gp in the tankard.</p>')
 + LT('galleon') + T('galleon', 2) + room(4, 'The Galley (Gobbet)', '10 min', gobbet_room('Galleon', 'A ship\'s galley with a stove, hanging pots and a biscuit barrel. A round, soft creature in a bib sits by a pantry hatch, hopeful, next to a little cart of eight covered dishes.', 'A pie tin with lime rind sits on a shelf. 40 gp in the biscuit barrel.'))
 + boss('Room 5: The Captain\'s Cabin (boss: Old Bilge)', 'The captain\'s cabin is dark and wet, and seawater sloshes at your ankles through a broken stern window. Something large and orange-brown watches from the shadows with one big eye. It curls a tentacle around a bedpost, very gently.',
   npc('Old Bilge', 'E8-Old-Bilge', 'A giant octopus, the ship\'s lonely pet', 'Company, and fish.', 'Never speaks. Tentacles tap in patterns: two taps for "yes."', 'Curls a tentacle around any shiny thing, including the party\'s gear, very gently.', 'It guards the captain\'s anvil and a moth-wing scrap in its den. It was a friend of the captain.') + '''
<p>1 giant octopus, 200 XP: Easy. Tentacles reach 15 ft and grab (escape DC 13; a friendly Bilge grabs gently and does no damage). Ink cloud once. It is in 3-foot water, so difficult terrain for the party.</p>
<p><b>Motive.</b> Old Bilge guards the captain\'s anvil because it was his friend, and it clutches shiny things because they remind it of him. <b>What it wants:</b> fish and company. <b>What ends it.</b> <b>Social:</b> a gift of fish plus Animal Handling DC 13, or Speak with Animals. <b>Physical:</b> half HP and it inks and retreats. <b>Other:</b> a thrown shiny draws a tentacle away, or the hatch is shut.</p>
<h4>Props</h4><ul><li><b>The rope and hook</b> (from room 3). Hook a bedpost and swing across, or lasso a tentacle (Athletics DC 12) to hold it.</li><li><b>The hatch.</b> Athletics DC 13 shuts it so Bilge cannot reach the party.</li><li><b>A thrown shiny.</b> One tentacle wraps it and Bilge has disadvantage on its next attack.</li><li><b>The lamps.</b> Douse them and the cabin goes dark. Everyone without darkvision has disadvantage on attacks.</li><li><b>Shove or Grab</b> is the lesson here: let Levi try a Grab contest on a tentacle.</li></ul>
<p><b>Moth detail.</b> Old Bilge clutches a moth-wing scrap. The anvil\'s maker\'s mark is Amberspire, and Dormir recognizes it. <b>The map pieces:</b> the first is in the chart chest in the cabin, the second is in the octopus\'s den among shiny things. Then Bryan arrives.</p>''')
 + flavor([['A. Crow\'s nest', 'A spyglass and a view of the whole cliff.', '20 gp in a tin.'], ['B. The hold', 'Barrels and crates.', 'Cap of Water Breathing (uncommon) in a crate.'], ['C. Crew bunks', 'Hammocks with names carved into the posts.', 'None'], ['D. Shipwright\'s forge', 'A lit forge and a dwarf-made anvil with an Amberspire mark (the lead).', '90 gp in the den by the anvil.']])
 + '<h3>Owner and gift</h3><p>Captain Hollis Quill. <b>If it is the first house:</b> a tern lands with a letter from the captain, who is alive and wants the Gull kept ready by a crew he trusts. Hand it over as a handout (the text is below, and on the Storybook). <b>If it is a later house:</b> he returns by rowboat and gives a sea chart, passage on the Gull and a hammock key.</p>' + PA.as_handout('quill-tern')
 + '<p><b>Lead:</b> the Amberspire maker\'s mark on the anvil. This points at the Hammer.</p><p><b>Spotlight.</b> Katara: the parrot clues and the unfinished letter. Gabrielle: the runes and the Amberspire anvil. Levi: the octopus (a Grab on a tentacle) and the crackers.</p>'
 + '<p class="small"><b>Bastion note:</b> Armory or Barrack, Smithy, Storehouse.</p>' + branch([
    ['They solve the lock without Dormir', 'It works. The runes look like letters if you squint. Dormir\'s check gives advantage.'],
    ['They fight Old Bilge', 'It inks and retreats at half HP, then sulks. It forgives after fish.'],
    ['They let the parrots out', 'They fly off and return at dinner time.']]))

PARTS = INTRO + L1 + L2 + L3 + L4 + L5
