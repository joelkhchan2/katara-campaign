"""Part 2: crawls 1 to 3 (Lantern House, Thimble Cottage, Old Gnarl Treehouse)."""
from h import *

CRAWL_INTRO = sec('crawls', '7. The five crawls (the party picks one)', '''
<p>Only the chosen house is played. The other four are prepped so any pick works, and they wait for later sessions (Bryan\'s receipt book lists them). Every crawl has the same three beats:</p>''' + table(['Room', 'What it is', 'Reward', 'Time'], [
    ['1. Puzzle', 'A Word Lock or a Hidden Objects scene, with a hint ladder.', 'The first map piece', '10 to 15 min'],
    ['2. Encounter', 'Different in every house: a fight, a social scene, a game or a mystery.', 'Coins and clues', '15 to 20 min'],
    ['Short rest', '"Take an hour." Lines up with the real break.', '', 'break'],
    ['3. Finale', 'Talk, trick or fight routes. A small moth detail in every finale.', 'The second map piece, the lead, one item, the base', '25 to 30 min']]) + '''
<p><b>Map pieces.</b> Whichever house the party clears first holds the same two pieces: the first is in room 1 and the second is in the finale. The map is cut into 10 jagged, irregular pieces, numbered 1 to 10, and the two Session 3 pieces are marked in the Wonder Map Reveal artifact (the Interactive tools box). They need not touch. One piece shows Baldur\'s Gate and the other a dark ring. Nobody can draw a partner line in Session 3. A ring starts to work only when the table holds the piece with its partner mark (see Appendix E).</p>
<p><b>Treasure.</b> About 150 gp over the three rooms and one item in the finale. Bryan\'s wagon adds about 300 gp and more.</p>
<p><b>Bryan\'s lie.</b> Every slip carries an "owner says" claim Bryan made up. Each crawl has evidence that contradicts it. Let the players find it. If they connect it, great. If not, the receipt book does it later.</p>
<p><b>Who owns it (only one is theirs).</b> Bryan\'s slips lie in every case: the owners did not "move away". They were driven out or are hiding from the Hawk\'s moths. Clear the <b>first</b> house and its owner reaches them with a gift of the house, for a reason that fits only that house (Lantern: the Thornwhistles cannot return and want a keeper for the light). At every <b>later</b> house the owner comes home. They give a reward instead of the house: a favor, a discount, an ally or a lead, plus a <b>guest key</b>, a standing offer of a room for a night and a meal. A guest key is not a home. The d4 bless only works at the base. If the table clears two houses in one session, the second owner simply returns in the wrap-up.</p>
<p><b>Outfitted base.</b> Whichever house they clear is fully furnished and outfitted: four bedrooms, kitchen, dining, parlor, library, baths, a lit forge, storage and outdoor space. Nothing to buy. The d4 bless after a long rest stays. Bastion (2024) begins at level 5 with two Special Facilities, so each crawl lists houses that suit it (facility names are from memory, check the DMG).</p>
<p><b>Moth detail.</b> Every room has a small sign the Hawk\'s moths were here. Do not explain it. Ask: "What do you notice?"</p>
<p><b>Unstable creatures.</b> The creatures were once ordinary. The Hawk\'s visit left them touchy. When the moths leave (Clue D), they settle. Say it once in the finale and let Katara notice.</p>
<p><b>Poison and sleep.</b> Anything that would knock a character out puts them to sleep. Nobody dies.</p>''', open_=False)


def listing_head(facts):
    return '<table class="facts">' + ''.join('<tr><th>%s</th><td>%s</td></tr>' % (a, b) for a, b in facts) + '</table>'


L1 = sec('c1', '7.1 The Lantern House (tide race)', img('A1-The-Lantern-House', 'The Lantern House, 1 Gull Stair, Harbor Cliffs') + listing_head([
    ['Wonder', 'The Horn (the Hawk has it). Map dot: a spiral.'],
    ['Map pieces', 'The same two Session 3 pieces. One shows the Horn ring in the northern desert, and the six marks on the lamp room floor match it.'],
    ['Bryan\'s lie', 'The harbor authority owns it. (The stamp reads "Authroity.")'],
    ['The truth', 'The Thornwhistle family kept the light for generations. They left in a hurry when the moths came.'],
    ['Evidence', 'A brass plate on the Keeper\'s Hall mantel: "Kept by the Thornwhistle family. Not for sale." The keeper\'s log names them. Investigation DC 12 on the slip catches the misspelling.'],
    ['Shape', 'A race: forty cliff steps, a riddle gate, a cave that floods, and a lamp room full of birds.']]) + '''
<h3>Arriving</h3>''' + read('Forty rough steps cut into the cliff lead up to a rusted gate. A sign hangs from one hinge: KEEPER WANTED, DO NOT APPLY BEFORE BREAKFAST. You hear gulls and wind, and you smell roses that should not still be blooming.')
 + '<p>Bryan stays at the foot of the stair with the wagon. "I\'ll mind the horse." Brinny looks at the sea and does not appear to mind. "Riveting," she says.</p>'
 + '<h3>Room 1: The Gate Lock (Word Lock: FLAME) <span class="tag">10 to 15 min</span></h3>' + img('D1-The-Gate-Lock', 'The gate lock: five brass letter wheels')
 + '''<p>The gate has a padlock of five brass letter wheels. The back of the hanging sign has a riddle scratched into the wood:</p><div class="read"><i>I am fed at dusk and starve at dawn. I climb the wall but have no feet. Give me water and I am gone.</i></div>''' + img('D4-The-Keepers-Sign', 'The back of the sign (add the riddle in your layout)', 'half')
 + hints('"What does a lighthouse keeper tend all night?"', '"It starts with F."', 'FLAME. (Five letters: F, L, A, M, E.)')
 + '<p><b>How it runs:</b> a Word Lock sheet (see Appendix C). Use the Word Locks player page on the tablet (green is the right letter in the right place, yellow is the right letter in the wrong place, faded grey is not in the word) or the printed sheet. Six guesses. No penalty for a miss.</p>'
 + '<p><b>Reward:</b> the gate swings open. A tin box in the gatehouse holds <b>the first map piece</b> and 20 gp. It has a torn jagged edge and a faint moth-dust smear.</p>'
 + '<div class="rules"><b>Rules moment:</b> d20 plus a number against a target (Insight or Investigation on the sign).</div>'
 + '<h3>Between rooms: the Keeper\'s Hall <span class="tag">3 min</span></h3>' + read('Inside the tower door is a round hall with a table for ten and a cold hearth. A brass plate hangs over the mantel, and a leather logbook lies open on a desk. A cellar door stands ajar, and cold air smells of salt and a very old fish.')
 + '<p>This is where the evidence lives. Let them read the plate ("Kept by the Thornwhistle family. Not for sale.") and the keeper\'s log (print it, see the Print section). Ask Katara: "Who does that sound like?" It contradicts Bryan\'s "harbor authority." The cellar door leads down to room 2.</p>'
 + '<h3>Room 2: The Sea Cave (a fight with a tide clock) <span class="tag">15 to 20 min</span></h3>' + read('A cellar door opens into a cave that breathes with the tide. A wooden dock runs along one wall, and five dog-sized crabs look up at you from it with soft blue light in their shells. The biggest one has a chipped claw and a great deal of dignity.')
 + npc('Sir Pinchley and his Four Cousins', 'E5-Sir-Pinchley', '5 giant crabs (glow-crabs)', 'To be left alone. The dock is theirs. They guard it because moths dusted the shells blue and made them jumpy.',
       'A deep, grumpy voice, like a retired colonel. Claws click for emphasis. His cousins echo him. He clicks his claw when someone is rude.', 'Raises the chipped claw to ask for quiet and holds it there.',
       'The Thornwhistles used to feed the crabs scraps. They miss the family.')
 + '<p><b>The fight.</b> 5 giant crabs. 125 XP raw, 250 adjusted: Easy. Stat block in Appendix A (reskin: they flash blue when startled).</p>'
 + '''<p><b>Tide clock (6 boxes).</b> Mark one box at the start of each round from round 2.</p>''' + table(['When', 'Effect'], [
    ['Round 2 (box 1)', 'The dock is wet. Difficult terrain.'], ['Round 4 (box 3)', 'Knee-deep. Athletics DC 10 to move more than 10 ft.'],
    ['Round 7 (box 6)', 'The water reaches the ledge. Sir Pinchley raises a claw and everyone must stop. A truce until low tide, and a trade. No damage from water.']])
 + '''<h4>Creative levers (say yes and set a DC)</h4><ul>
<li><b>The chipped claw.</b> Fix it (Mending, Cure Wounds, or Medicine DC 10) and Sir Pinchley calls off his cousins. He is grateful and tells them the Thornwhistles left "when the winged one came."</li>
<li><b>Light cantrip on a coin</b> lures the crabs off the dock.</li>
<li><b>Shove a crab into the tide</b> (Athletics contest against its Acrobatics +2). A grabbed crab cannot flee.</li>
<li><b>Sillier:</b> the crabs clack applause when someone does something clever.</li></ul>
<p><b>Motive.</b> The moths dusted the crabs' shells, and every footstep now sounds like an intruder. Sir Pinchley promised the Thornwhistles he would hold the dock until they came back, and he takes "winged" visitors for the ones who drove them out.</p>
<p><b>What he wants.</b> Proof the party is not the winged ones, and the family home safe.</p>
<p><b>What ends it.</b> <b>Social:</b> mend the claw, or tell him honestly why they are here (Persuasion DC 12). <b>Physical:</b> two cousins fall and the rest retreat, or Sir Pinchley asks for terms at half HP. <b>Other:</b> the round 7 tide truce, or a fish thrown to the far ledge draws the cousins off.</p>
<p><b>Rewards:</b> 40 gp of pearls on the dock and a <b>spell scroll (Cure Wounds, 1st level)</b> in the waxed emergency kit under the boat seat. Dormir can cast it, and so can Levi if he plays a Ranger or Artificer. Judy cannot. Anyone can tell what it is with an Arcana check (DC 11) or by asking Dormir. Swap the spell to suit the table. Short rest here.</p>
<h3>Finale: The Lamp Room <span class="tag">25 to 30 min</span></h3>''' + img('B1-Lantern-House-Keepers-Hall', 'The Keeper\'s Hall (the base interior)', 'half')
 + read('The lamp room is white and gold. A flame that is not fire burns inside a lens of nested glass rings, with mirrors all around the room. Two flocks of ravens argue in the rafters, a giant eagle stares from a nest by the window, and dozens of moths sit in glass cages that hang from the rafters in neat rows.')
 + npc('The giant eagle', 'E12-The-Giant-Eagle', 'Nest guardian', 'To keep her eggs safe.', 'Silent. She understands Common and Auran. She answers with eyes and wing positions.', 'Tilts her head and fans one wing toward whatever she is threatened by.', 'She nested here because the lamp light is warm. The ravens bother her but she has not fought them.')
 + '''<p><b>Motives (nobody is guarding the lamp).</b> The eagle lives here because the lamp is warm and her eggs are safe from anything that walks. The two raven flocks hoard here because the lens and the brass sun are the shiniest things for miles, and each flock thinks the room is theirs. They have begun pecking at the eggs, which look shiny too. The moth dust has made everyone short-tempered, and the moths in the cages are watching for the Hawk and report back.</p>
<p><b>What they want.</b> Eagle: the eggs safe. Ravens: shiny things, and the room to themselves. Moths: to be left alone to watch.</p>
<p><b>What ends it.</b> <b>Social:</b> Persuasion DC 13 with a gift, or Speak with Animals, and the ravens agree to move out. <b>Physical:</b> reduce a swarm to half and the other flock flees, though the eagle joins if the nest is hit. <b>Other:</b> a shiny trade (the stolen shinies back for a prize), or shutters closed and the room dark long enough that the ravens roost.</p>
''' + '<p><b>Creatures:</b> 2 swarms of ravens and 1 giant eagle. 300 XP raw, 600 adjusted: Medium, just under Hard. The eagle fights only if her nest is threatened. The ravens have been stealing shiny things, including the second map piece, which has a foil seal.</p>'
 + '''<ul>
<li><b>Use the room.</b> These are tools, not a puzzle. Offer them when someone looks around or asks what is here.
<ul><li><b>The lens beam.</b> A rolling mirror stand sends the beam across the room. An action to swing it (Str or Dex check DC 10) makes a 5-ft wide, 30-ft line. Creatures in it make a Con save DC 12 or are blinded until the end of their next turn. The beam hits friends too.</li>
<li><b>The shutter cord.</b> An action to pull (DC 10). The room goes dark. Everyone without darkvision has disadvantage on attack rolls until the shutters are opened again. The ravens settle more easily in the dark.</li>
<li><b>Shiny toss.</b> Throw a coin or any shiny thing, or put Light on it. One raven swarm chases it, and has disadvantage on attacks until the end of its next turn.</li>
<li><b>The moth cages.</b> Each cage is AC 10 with 1 HP. Breaking one lets its moths scatter and drops a 10-ft cloud of dust that is heavily obscured for a minute. It blocks sight for both sides.</li></ul></li>
<li><b>Talk route.</b> The eagle understands Common. Persuasion DC 13 with a gift (a fish, a safe corner, the shiny things back). A Ranger can use Speak with Animals.</li>
<li><b>Fight route.</b> Faerie Fire on the ravens, Burning Hands on a swarm. The eagle joins if the nest is hit.</li></ul>
<p><b>Moth detail (Clue D).</b> When the room is calm, the moths in the cages drift out through the gallery door and the birds settle at once. Ask Katara what she notices.</p>
<p><b>The six marks.</b> Beneath the lens, six small marks in the dust form a ring with an empty middle: a spiral, a diamond, a triangle, a wavy line, a plus sign, a circle with a dot. Do not explain them. Ask: "What do you think those are?"</p>''' + img('F2-The-Six-Marks', 'The six marks (a handout)', 'half') + img('F3-The-Keepers-Log', 'The keeper\'s log (a handout; text in the Print section)', 'half')
 + '''<h3>Rewards</h3><ul><li><b>The second map piece</b> in the ravens\' stash with the stolen shiny things.</li><li><b>Item:</b> Driftglobe (uncommon).</li><li><b>Coins:</b> 90 gp from the stash. Total about 150 gp.</li><li><b>Lead:</b> the six marks and the moths point at the Hawk and the Horn.</li></ul>
<p><b>Spotlight.</b> Katara: the riddle, the log and the six marks. Gabrielle: Light on a coin, Cure Wounds on Sir Pinchley\'s claw. Levi: Grab or Shove a crab, swinging the lens stand, and his book if it is birds or puzzles.</p>
<h3>The base, fully outfitted</h3><p>Keeper\'s Hall (kitchen, dining for ten), four wedge-shaped bedrooms, two baths, Reading Room, Chart Room, Oil Cellar with a lit forge, Sea Cave with dock and boat, Lamp Room. The Keeper\'s Light keeps it warm and looks brighter from outside when someone is home. Ask each player where in the lighthouse their wish from Scene 4 lives, and let them place it.</p>
<p class="small"><b>Bastion note (level 5, 2024 rules, check the DMG):</b> Library or Arcane Study (Reading Room and Chart Room), Smithy (Oil Cellar), Sanctuary or Storehouse (Sea Cave).</p>''' + branch([
    ['They skip the riddle and break the gate', 'Strength DC 15, loud. The ravens wake. Start room 2 with the ravens circling overhead (no mechanical effect, just noise).'],
    ['They befriend Sir Pinchley', 'He becomes the base\'s guard. His cousins carry the party\'s boat.'],
    ['They wait for low tide', 'Say yes. Skip the clock. No time pressure, no reward lost.'],
    ['They attack the eagle', 'She is not evil. Roll a few rounds, then the ravens panic and scatter. The nest is not harmed unless they choose it. Use as a lesson: "You did not have to."']]))

L2 = sec('c2', '7.2 Thimble Cottage (cozy mystery)', img('A4-Thimble-Cottage', 'Thimble Cottage, 9 Thimble Lane') + listing_head([
    ['Wonder', 'The Vial (the Hawk has it). Map dot: a diamond.'],
    ['Map pieces', 'The same two Session 3 pieces (see the reveal artifact).'],
    ['Bryan\'s lie', 'A retired seamstress moved to the country.'],
    ['The truth', 'She did not move away. She fled out the back, sneezing dust, when a man in a big hat started leaving sugar for the spoons. She is Meredith Thimble, and she is at her sister\'s across the river.'],
    ['Evidence', 'Unopened letters addressed to her on the hall table. The calendar is crossed out to a Tuesday. Her good scissors still hang on the wall. The Teaspoon eventually confesses.'],
    ['Shape', 'Almost no combat. The house reacts, the spoons gossip, and someone is fibbing.']]) + '''
<h3>Arriving</h3>''' + read('The cottage is the size of a garden shed, wedged between a cobbler and a chandler. A round window with a flower box looks at you, and a brass bell-pull shaped like a key hangs by the door. Anyone taller than a halfling has to duck. Step over the threshold and the cottage breathes out: the hall lifts and widens, and the inside is a full-sized home.')
 + '<p>Bryan is too tall for the door. He hands over the keys and stays in the lane. "I\'ll mind the lane." (Later: he never came in. He pushed the sugar cube through the round window.)</p>'
 + '<h3>Room 1: The Hall of Coats (Hidden Objects, 4 items) <span class="tag">10 to 15 min</span></h3>' + img('C1-Thimble-Cottage-Hall-of-Coats', 'Print this scene. Items: fox tile, owl tile, hare tile, heron tile.')
 + '''<p>The inner door has four carved animals: a fox, an owl, a hare and a heron. Under each is an empty brass slot. The seamstress built it as a lock against thieves. The four brass tiles are hidden in the hall clutter.</p>''' + table(['Item', 'Where (DM key)'], [
    ['Fox tile', 'Half under the edge of the rug (bottom right).'], ['Owl tile', 'On the shelf among the thread spools (top left).'],
    ['Hare tile', 'Poking out of a coat pocket (the purple coat).'], ['Heron tile', 'In the umbrella stand (right).']])
 + '<p><b>Bonus items (not on the list):</b> a gold button on the hall table (5 gp) and a pair of brass-tipped knitting needles stuck in the yarn basket (10 gp). The scissors on the wall hook, the pile of unopened letters and the wall calendar are the plant for the lie. Do not point at them.</p>'
 + hints('"Which part of the room?"', '"Look at the shelf. Or the stand."', 'Point at one tile.') + '<p><b>Rules moment:</b> ability checks. Investigation DC 10 finds a tile fast.</p>'
 + '<p><b>Reward:</b> all four tiles in the slots and the door opens. <b>the first map piece</b> is in the seamstress\'s pattern envelope on the sewing table, with 30 gp in a tea tin.</p>'
 + '<h3>Room 2: The Long Kitchen (the Teaspoon Brigade, and Who\'s Fibbing) <span class="tag">15 to 20 min</span></h3>' + read('The kitchen smells of bread and apples, and a long table is laid for tea. Three silver spoons hover over it. When you step in, they all turn to look. One taps the table and another pours.')
 + npc('The Teaspoon Brigade', 'E10-The-Teaspoon-Brigade', '3 flying swords reskinned as spoons', 'Company. They have been lonely and frightened since the owner left.',
       'The Teaspoon is prim and fussy. The Dessert Spoon is hearty. The Ladle speaks slowly and warmly. All "talk" by tapping, clinking and pouring. Say what they mean aloud.',
       'They tilt toward whoever speaks, like listening heads.', 'A man in a big hat pushed a sugar cube through the round window and told the Teaspoon to say one false thing. It told it. It feels awful.')
 + '''<p>3 flying swords. 150 XP raw, 300 adjusted: Easy. They poke the unwelcoming and clink the polite.</p>
<p><b>Motive.</b> Madam left in a hurry and has not come back, and the spoons are lonely and frightened. The sugar-cube man made the Teaspoon lie, and it feels terrible. <b>What they want:</b> company, and for Madam to come home. <b>What ends it.</b> <b>Social:</b> take tea and be kind (DC 10), or catch the lie. <b>Physical:</b> two spoons fall and the third drops to the floor and sulks. <b>Other:</b> the sugar bowl (see props).</p>
<h4>Props in the kitchen</h4><ul><li><b>The teapot.</b> An action to pour. One spoon is distracted for a round (disadvantage on its attacks).</li><li><b>The sugar bowl.</b> Offer it. The spoons ignore attackers while it is on the table, until someone takes it away.</li><li><b>The tablecloth.</b> Pull it (Dex DC 12) and the tea set crashes. The spoons rush to catch it.</li></ul>'''
 + '''<h4>Who\'s Fibbing (card 1)</h4><p>Sit and take tea (DC 10 Persuasion or Performance to be welcome). Then ask: "What happened to the owner?" Each spoon makes two statements. Exactly one is false. Print the card (Appendix C).</p>''' + table(['Spoon', 'Statement', 'True?', 'How the players can check'], [
    ['Teaspoon', '"Madam left on a Tuesday."', 'True', 'The calendar by the door is crossed out to a Tuesday.'],
    ['Teaspoon', '"She took her good scissors with her."', '<b>FALSE</b>', 'The scissors hang on the wall hook in the Hall of Coats.'],
    ['Dessert Spoon', '"The letters on the hall table are all for her."', 'True', 'Read the envelopes.'],
    ['Dessert Spoon', '"The smithy got too loud, so she left."', 'True', 'Sooty walls and a loud forge, if they have seen it.'],
    ['Ladle', '"Nobody has come to tea in a month."', 'True', 'Dust on the cups.'],
    ['Ladle', '"She always locks the pantry."', 'True', 'The pantry has a heavy lock.']])
 + '<p><b>The confession.</b> Caught, the Teaspoon wobbles: "A man in a big hat pushed a sugar cube through the round window. He said to tell everyone she took her scissors and moved to the country. He never came in. She ran out the back, sneezing dust." The spoons then answer questions freely. The fight route is quick and silly: they clatter to the floor and the owner is upset later.</p>'
 + '<div class="rules"><b>Rules moment:</b> social encounter. "You can talk, trick or fight. Which?"</div>' + dials('Skip the sit-down. One spoon says the false line and the Ladle gives it away.', 'The spoons argue over the biscuits.', 'One spoon hides a key and demands a compliment.')
 + '<h3>Finale: The Smithy <span class="tag">25 to 30 min</span></h3>' + read('The smithy opens off the back garden and the forge is already hot. Something large and rust-colored is chewing a bucket of horseshoes in the corner. It sniffs, sneezes, then wiggles its feelers at your belt buckle.')
 + npc('The rust monster', 'E13-The-Rust-Monster', 'Hungry creature (Biscuit)', 'Iron. It has been hungry since the owner left.', 'Snuffles, sneezes, a wet crunching sound. Says "crunch" in a very sad voice.', 'Antennae swivel toward every bit of metal in the room.', 'It was a pet of Meredith Thimble\'s late husband the smith. A leather collar reads "Biscuit". It is not cruel.')
 + '''<p>1 rust monster, 100 XP: Easy. Hungry, not cruel. For this table, its antennae only eat what is offered: buckets, horseshoes, nails and anything a player chooses to hold out. Dormir may risk a piece of her own armor for a reward (Biscuit's collar hides a small pouch of silver). Nobody loses gear by surprise.</p>
<p><b>Motive.</b> Biscuit has had nothing but old horseshoes since the smith died and Meredith left, and the moth dust in the flue makes it sneeze and panic. <b>What it wants:</b> iron, and someone to feed it. <b>What ends it.</b> <b>Social:</b> Animal Handling DC 13, or a name (read the collar). <b>Physical:</b> reduce it to half HP and it flees to the cellar. <b>Other:</b> the nail bucket, the cellar hatch, or the lodestone.</p>
<h4>Props in the smithy</h4><ul><li><b>The bellows.</b> An action to work them: a sooty, heavily obscured 10-ft cloud for a minute.</li><li><b>The lodestone on a rope.</b> Swing it and Biscuit's antennae follow it. Disadvantage on its attacks until the end of its next turn.</li><li><b>The quench trough.</b> Biscuit will not step into water. A line of splashed water keeps it back.</li><li><b>The cellar hatch.</b> A readied drop has advantage.</li></ul>
<ul><li><b>The trick.</b> A bucket of nails is in the cellar (Investigation DC 10). Lure it into the garden. Animal Handling DC 13 calms it.</li>
<li><b>Levers.</b> Shut it in the cellar with the nail bucket (Athletics DC 13). Leave a trail of nails out the back. Hand it a horseshoe so it ignores Dormir\'s armor for a round. A readied "when it reaches for the nails, I drop the hatch" gets advantage.</li></ul>
<p><b>Moth detail.</b> Moth dust coats the flue. <b>the second map piece</b> is tucked in the bellows, where a moth hid it.</p>
<h3>Rewards</h3><ul><li><b>the second map piece</b> in the bellows.</li><li><b>Item:</b> Clockwork Amulet (common).</li><li><b>Coins:</b> 50 gp in kitchen drawers, 70 gp by the forge. About 150 gp total with room 1.</li><li><b>Lead:</b> a clock on the mantel stopped at the same minute as a clock in the attic. Under the attic clock sits an empty glass bottle stamped with a diamond, the same diamond as on the map. This points at the Vial. A door that appears behind the pantry on cloudy days is a later hook.</li></ul>
<p><b>Spotlight.</b> Katara: Who\'s Fibbing and the planted evidence. Gabrielle: the Smithy. Dormir\'s family forges bright metal, so she can read the forge and decide whether to risk her armor. Levi: tea with the spoons, the nail bucket and the lodestone.</p>
<h3>The owner and the base</h3><p><b>If this is the first house:</b> Meredith Thimble comes to tea at the cottage in the wrap-up. She sees the spoons happy. She says the dust and the smithy are too much for one old woman, and the spoons need company more than she needs the house. She keeps one guest room. Hand over the listing card as a deed.</p>
<p><b>If it is a later house:</b> Meredith comes home. She gives each PC a patched traveling cloak with a hidden pocket and a guest key to her pantry door.</p>
<p><b>The base, fully outfitted.</b> Hall of Coats, Long Kitchen (table seats ten), Great Room with a rug woven as a map of Baldur\'s Gate, Reading Loft, four bedrooms that furnish themselves, two baths, Smithy with a forge, Conservatory, Attic Observatory. Doors adjust to the height of whoever opens them. The cottage never speaks.</p>''' + img('B4-Thimble-Cottage-Great-Room', 'The Great Room (the base interior)', 'half')
 + '<p class="small"><b>Bastion note:</b> Smithy or Workshop (the Smithy), Library (Reading Loft), Garden or Greenhouse (Conservatory).</p>' + branch([
    ['They never notice the scissors', 'The Ladle blurts, "She would never leave without her scissors!" and the Teaspoon wilts.'],
    ['They attack the spoons', 'Quick and silly. Spoons clatter. The kitchen stove goes out. The seamstress is sad in her later letter.'],
    ['They free the rust monster instead of luring it', 'It becomes a smithy pet. Dormir must keep her armor away from it.'],
    ['They fix the stopped clock', 'Say yes. It starts, and a second clock chimes upstairs. The Vial lead is warm.']]))

L3 = sec('c3', '7.3 Old Gnarl Treehouse (an ally crawl)', img('A3-Old-Gnarl-Treehouse', 'Old Gnarl Treehouse, end of Mossy Row') + listing_head([
    ['Wonder', 'The Seed (location unknown). Map dot: a triangle.'],
    ['Map pieces', 'The same two Session 3 pieces (see the reveal artifact).'],
    ['Bryan\'s lie', 'A wizard owned it and moved away years ago.'],
    ['The truth', 'Nobody owns Old Gnarl. Sorrel the dryad has lived in it since it was an acorn.'],
    ['Evidence', 'Sorrel: "I have lived here since it was an acorn. No wizard ever signed for it." Her apron holds the only papers: none.'],
    ['Shape', 'The dryad Sorrel travels with them and helps them make choices.']]) + '''
<h3>Arriving</h3>''' + read('A great oak stands at the end of Mossy Row, wrapped in a spiral stair, with round windows set in its trunk and a glass crown at the top. Bees drift in and out of a gap near the top. The door is one wooden leaf carved with leaves. It smells like rain.')
 + '<p>Bryan stays at the foot of the tree. "Bees. I have a condition."</p>'
 + '<h3>Room 1: The Trunk Door (Word Lock: GLADE) <span class="tag">10 to 15 min</span></h3>' + img('D2-The-Trunk-Door', 'The trunk door: five wooden rings')
 + '<p>The carved door has five wooden rings with letters. A line is cut into the frame:</p>' + read('<i>Where the trees step back and the sun comes in, deer step out to feed. What is this place?</i>')
 + hints('"A clearing in the forest."', '"It starts with G."', 'GLADE.') + '<p><b>Reward:</b> in a hollow knot beside the door, an acorn-cap pouch holds <b>the first map piece</b> and 20 gp.</p>'
 + '<h3>Room 2: Sorrel the dryad (a social scene) <span class="tag">15 to 20 min</span></h3>' + read('A woman with bark-brown skin and leaf-green hair looks up from a watering can. "Oh good, tenants. I was starting to think the wasps would win."')
 + npc('Sorrel the dryad', 'E6-Sorrel-the-Dryad', 'Friendly NPC (companion)', 'The wasps out of the honey room, but not hurt. She is worried about the bees.', 'Dry, direct and a little bossy. She says "Mm" before every opinion. She calls the party "tenants" until she likes them.', 'Wipes her hands on her apron, which is full of seed packets.', 'She knows the moths came with the winged stranger. She has a seed packet with a map of a grove. She will show it at the end.',
       '<p><b>Companion rules.</b> She travels with them and can cast entangle or barkskin if asked politely. She never attacks. If a player wants to play her, say no. You play her.</p>')
 + '<p>Persuasion DC 13 or Nature DC 10 to show the party understands her worry. Two awakened shrubs follow her around waving rakes and making small grunting noises.</p>'
 + '<h4>She asks the party to choose how to go up</h4>' + table(['Route', 'What it is', 'Check'], [
    ['The spiral stair', 'Safe and slow. She tells a story on the way and gives each PC 2 goodberries.', 'None'],
    ['The rope bridges', 'Fun and wobbly.', 'Acrobatics DC 10, or a fall into a net (no damage)'],
    ['The vine lift', 'Ask the tree politely. Fast, but the wasps notice.', 'Nature DC 10']])
 + '<p>She also asks: "How do you want the wasps out? Smoke, honey, or a polite word with the shrieker?" Their answer sets their tools for the finale.</p><p><b>If they want a skirmish:</b> the two awakened shrubs "test" the party by rushing at them with rakes. 20 XP, harmless.</p>'
 + '<h3>Finale: The Honey Room <span class="tag">25 to 30 min</span></h3>' + read('The honey room is amber and sticky and smells like a candy shop. Something shrieks when you step in, a long high wail from a bulb on a stalk. Two fat wasps the size of hounds turn toward the noise.')
 + '''<p>2 giant wasps and 1 shrieker. 210 XP raw, 420 adjusted: Easy to Medium.</p><ul>
<li><b>Calm route.</b> Smoke the nest (Burning Hands, or a lantern). Lure the wasps with a dish of honey (Nature DC 10). Hush the shrieker with a blanket (Stealth or Sleight of Hand DC 10).</li>
<li><b>Dryad route.</b> Sorrel entangles the wasps. She can charm the bees but not the wasps.</li>
<li><b>Fight route.</b> Quick. At 0 HP a wasp falls asleep instead of dying. Nobody dies.</li>
<li><b>Levers.</b> Shove or grab a wasp to keep it from the shrieker (they are Medium, so it works).</li></ul>
<p><b>Motive.</b> The moths dusted the honey room, so the wasps defend the dusted honey and Sorrel\'s bees are scared of them. The shrieker screams at light and noise and calls the wasps. <b>What they want:</b> the honey left alone and quiet. <b>What ends it.</b> <b>Social:</b> Sorrel asks the wasps politely, or the party hushes the shrieker (blanket, DC 10). <b>Physical:</b> a wasp at 0 HP falls asleep, and the other flees. <b>Other:</b> a honey dish lure, or smoke.</p>
<h4>Props in the honey room</h4><ul><li><b>The smoke lantern.</b> An action to open it: a heavily obscured 10-ft cloud, and the wasps have disadvantage on attacks in it.</li><li><b>Honey dish toss.</b> One wasp chases it and has disadvantage on attacks until the end of its next turn.</li><li><b>The sticky floor.</b> The room\'s rim is difficult terrain.</li><li><b>The awakened shrubs.</b> One can shove a wasp with its rake (Sorrel asks, never orders).</li></ul>
<p><b>Moth detail.</b> Moths circle the honey, drawn to the amber light. <b>the second map piece</b> is stuck in the honeycomb.</p>
<h3>Rewards</h3><ul><li><b>the second map piece</b> in the honeycomb.</li><li><b>Item:</b> Pot of Awakening (common): a small flowerpot with a sleepy sprout that wakes and chirps if its owner is in danger.</li><li><b>Coins:</b> 130 gp from old pouches in the hive plus 20 gp from room 1: about 150 gp. A jar of honey that does not run out.</li><li><b>Lead:</b> a seed packet in Sorrel\'s apron marked with a hand-drawn map of a grove that regrows overnight. This points at the Seed.</li></ul>''' + img('F4-The-Seed-Packet', 'The seed packet (a handout)', 'half')
 + '<h3>The base, fully outfitted</h3><p>Root Hall, Hearth Kitchen, Dining Deck for eight, Great Room, four bedroom pods on four platforms, a bath with a copper tub in a knothole and a rain-barrel shower, Crown Library, Honey Room, Workshop with a lit forge. Sorrel keeps a hammock in a tree and says she was here first.</p><p class="small"><b>Spotlight.</b> Katara: the seed packet map and the wizard lie. Gabrielle: Light on the amber honey. Levi: the vine lift and the blanket for the shrieker.</p><p><b>Owner and gift.</b> Nobody owns Old Gnarl, so Sorrel is the owner. <b>If it is the first house:</b> she says "Mm, you are tenants now" and takes the party in. She keeps her hammock and a share of the honey. <b>If it is a later house:</b> Sorrel keeps the home. The party gets goodberries, a jar of honey and a guest key in the form of a knothole door.</p>' + img('B3-Treehouse-Great-Room', 'The Great Room (the base interior)', 'half')
 + '<p class="small"><b>Bastion note:</b> Garden or Sanctuary (Crown Library and the grounds), Library, Workshop or Smithy.</p>' + branch([
    ['They refuse Sorrel\'s help', 'She says "Mm" and goes back to her watering. She shows up at the finale anyway, annoyed.'],
    ['They want to hurt the wasps', 'Sorrel asks them not to kill. Say yes. The wasps sleep.'],
    ['They ask Sorrel to live in the base', 'She already does. "I was here first."'],
    ['They skip the stair, bridges and lift', 'They can climb the trunk (Athletics DC 12). Sorrel shouts instructions from below.']]))

PARTS = CRAWL_INTRO + L1 + L2 + L3
