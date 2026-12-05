"""Part 3: crawls 4 and 5, Bryan, wrap-up."""
from h import *
from p2 import listing_head

GOBBET_FORMS = [
    # food, form, AC, HP, speed, actions, hint
    ['Barley soup', 'Weak Baby', '8', '6', '10', '<b>Bonk</b> +1, 1 bludgeoning. <b>Bonus: Wail.</b> One creature within 10 ft, Wis DC 10, on a fail it cannot take reactions until its next turn. <b>Weak:</b> its damage is never more than 1.'],
    ['Pizza', 'Mamma Mia', '12', '14', '20', '<b>Meatball Toss</b> ranged +4, 20/40 ft, 1d6+2 bludgeoning. <b>Bonus: Scold.</b> One creature within 30 ft that can hear it, Wis DC 11, on a fail disadvantage on its next attack. <b>Hint (once, on its first turn):</b> "Eh! Wrong-a food! A door-a wants a <i>key</i>. Feed-a me the <i>lime</i>!" (big, friendly, over-the-top Italian-style accent).'],
    ['Roast chicken', 'Chicken', '11', '12', '30', '<b>Peck Peck</b> two attacks, +4, 1d4+2 piercing each. <b>Bonus: Cluck Dash.</b> Dash toward the nearest creature (it must chase). Only clucks.'],
    ['Cheese', 'Mouse', '13', '6', '30', '<b>Nibble</b> +3, 1d4 piercing. <b>Bonus: Squeak Scramble.</b> Disengage or Hide. <b>Tiny Squeeze:</b> moves through gaps 3 inches wide. Weak.'],
    ['Honey', 'Honey Bear', '13', '24', '25', '<b>Claw</b> +5, <b>2d6+2</b> slashing, and the target is sticky (speed -10 until the end of its next turn). <b>Bonus: Bear Hug.</b> Grab a creature it hit this turn (escape DC 12). A grabbed creature takes 1d6 bludgeoning at the start of the bear\'s turn. <b>Strong.</b>'],
    ['Hot pepper', 'Spark Sneezer', '11', '14', '20', '<b>Sneeze</b> 15-ft cone, Dex DC 12, 2d6 fire on a fail, half on a success. It ignites nothing. <b>Bonus: Wind-up.</b> The next Sneeze deals 3d6 (obvious, so it is dodgeable). <b>Strong.</b>'],
    ['Cake', 'Birthday Bouncer', '13', '18', '25', '<b>Slam</b> +5, 1d8+3 bludgeoning. <b>Bonus: Pop Confetti.</b> 10-ft burst, Con DC 12 or blinded until the end of its next turn. <b>Bouncy:</b> leaps 20 ft with no run-up.'],
    ['<b>Key Lime Pie</b>', '<b>The Key</b>', '15', '1', '0', 'Gobbet becomes a <b>Tiny brass key</b> with a lime-green ribbon. An object. Immune to all damage. Takes no actions. Picking it up is a free object interaction. It fits the keyhole of the round door.'],
]

GOBBET_BLOCK = ('<div class="stat"><h4>GOBBET</h4><div class="meta">Small fey (shapechanger), unaligned</div>'
    '<p><b>Armor Class</b> 10 (see forms) | <b>Hit Points</b> 10 in base form | <b>Speed</b> 20 ft.</p>'
    '<table class="abil"><tr><th>STR</th><th>DEX</th><th>CON</th><th>INT</th><th>WIS</th><th>CHA</th></tr><tr><td>10 (+0)</td><td>12 (+1)</td><td>14 (+2)</td><td>6 (-2)</td><td>10 (+0)</td><td>12 (+1)</td></tr></table>'
    '<p class="x"><b>Senses</b> darkvision 30 ft., passive Perception 10<br><b>Languages</b> understands Common, cannot speak (except as Mamma Mia)<br><b>Challenge</b> 1 (200 XP, but award nothing: it is a puzzle monster)</p>'
    '<h5>Traits</h5>'
    '<div class="ab"><b>You Are What You Eat.</b> When Gobbet eats a snack, it takes that food\'s form at once, with that form\'s AC, HP and speed (the form\'s HP is full when it changes). Any damage a form took is gone when it changes.</div>'
    '<div class="ab"><b>Snack Swipe.</b> At the start of its turn in rounds 1, 3, 5 and so on (odd rounds), Gobbet swipes a snack from the cart and changes form before it acts. Roll a d8: 1 soup, 2 pizza, 3 chicken, 4 cheese, 5 honey, 6 pepper, 7 cake, 8 pie. In even rounds it acts in its current form.</div>'
    '<div class="ab"><b>Nap Time.</b> At 0 HP Gobbet never dies. It falls asleep in base form. While asleep it does not swipe or act. It can be fed.</div>'
    '<div class="ab"><b>Lullaby.</b> A creature within 5 ft can use its action on a DC 10 Performance, Persuasion or Animal Handling check. On a success the current form falls asleep, no damage needed. Any creature can try this every turn.</div>'
    '<h5>Ways to steer Gobbet</h5>'
    '<div class="ab"><b>Feed It.</b> A creature adjacent to Gobbet uses its action to put a snack from the cart in its mouth. No roll. Gobbet eats it and changes form at once. A sleeping Gobbet wakes in that form. The swipe cycle starts over (the next swipe is two rounds later).</div>'
    '<div class="ab"><b>Rig the Snack (Sleight of Hand).</b> A creature within 10 ft of the cart uses its action and makes a Dexterity (Sleight of Hand) check, DC 12. On a success, the snack it names is the one Gobbet swipes at its next swipe. On a failure, Gobbet swipes a random snack (d8). A second creature can Help (advantage).</div>'
    '<h5>Actions (base form)</h5>'
    '<div class="ab"><b>Hungry Pat.</b> Gobbet pats its belly and nudges the nearest creature holding food. No damage. It does nothing else until it swipes.</div></div>')

L4 = sec('c4', '7.4 The Cloud-Moored Teahouse (a chain of games)', img('A2-The-Cloud-Moored-Teahouse', 'The Cloud-Moored Teahouse, Berth 12') + listing_head([
    ['Wonder', 'The Song (the deep sea). Map dot: a wave.'],
    ['Map pieces', 'The same two Session 3 pieces (see the reveal artifact).'],
    ['Bryan\'s lie', 'A tea merchant tired of the wind gave it up.'],
    ['The truth', 'The owner, Gran, left to visit a sick friend and meant to come back. She did not give it up.'],
    ['Evidence', 'A note pinned in the kitchen in Gran\'s hand: "Back at the full moon. Mind the pot. Do not sell!" Gobbet\'s pantry sign. The pseudodragon.'],
    ['Shape', 'No real fights. The cloud drifts a little more each room.']]) + '''
<h3>Arriving</h3>''' + read('A giant porcelain teapot floats above Baldur\'s Gate harbor, tied by silver ropes to a berth. Its spout puffs a thick white cloud that wraps the whole house. A rope ladder hangs from the cloud\'s edge. Wind chimes ring thin and silver.')
 + '<p>The cloud is thin today. Bryan stays on the pier: "The harbormaster won\'t let wagons out here. And I get dizzy."</p>'
 + '<h3>Room 1: The Steam Valve (Hidden Objects, 6 items) <span class="tag">10 to 15 min</span></h3>' + img('C2-Teahouse-Lounge', 'Print this scene. Items: valve wheel, pressure gauge, cork stopper, washer ring, whistle cap, steam knob.')
 + '''<p>The cloud is thin and the house is sinking an inch a minute. The spout\'s steam valve has lost six brass fittings, scattered around the cluttered lounge among cushions, cups and teaspoons. Put them back and the spout breathes again.</p>''' + table(['Item', 'Where (DM key)'], [
    ['Valve wheel', 'Under a cushion (left).'], ['Pressure gauge', 'In a teacup (center table).'], ['Cork stopper', 'In the sugar bowl (center table).'],
    ['Washer ring', 'Hanging on a hook with the spoons (top right).'], ['Whistle cap', 'Behind the chair, a small domed brass cap (right).'], ['Steam knob', 'On the windowsill (top left).']])
 + '<p><b>Optional finds (prizes):</b> a silver teaspoon on a saucer (5 gp) and a small brass candle lantern on the big table (10 gp). The players\' web page shows a gold shower and a pop-up for each.</p>'
 + hints('"Which part of the room?"', '"Check the table."', 'Point at one.') + '<p>If they take too long, the Landing bumps the harbor wall with a harmless thump. Do not make it a penalty.</p>'
 + '<p><b>Reward:</b> when the valve is whole, a torn piece of paper that a moth stuffed into the spout pops out on a rush of cloud. That is <b>the first map piece</b>. The house rises an inch and the chimes ring.</p>'
 + '<h3>Room 2: Gran\'s Pantry and Gobbet (a feeding puzzle) <span class="tag">15 to 25 min</span></h3>'
 + read('A narrow pantry runs back from the lounge. White shelves and blue-flowered jars climb from floor to ceiling. At the far end is a small round door with limes carved all around the frame and a keyhole but no key. A round, soft, jelly-bellied creature in a bib sits in front of it, looking hopeful. In the middle of the floor is a little cart with eight covered dishes.')
 + '''<p><b>Set up.</b> Gobbet is a pantry creature that Gran fed, and it turns into whatever it eats. The moths scrambled it, so now it grabs snacks off the cart on its own. A small round door at the back leads to the Kettle Kitchen. The door has no key. The only way through is to get Gobbet to become the key. The right snack is <b>Key Lime Pie</b>. The seven other foods turn Gobbet into funny and sometimes grumpy forms.</p>
<p><b>The cart.</b> Eight covered dishes, each a card: barley soup, pizza, roast chicken, cheese, honey, hot pepper, cake and key lime pie. Let the players see the cards (see the Print section). Do not say which does what.</p>''' + img('B2-Teahouse-Kettle-Kitchen', 'The Kettle Kitchen, beyond the round door', 'half')
 + '<h4>Short mode (use this at the table)</h4><p>Gobbet changes <b>only when someone feeds it</b>. No swipes, no d8, no initiative. Each fed snack is one action, and the form it takes talks and acts for a round or two, then yawns back to base. Use the full rules below only if the table wants the chaos.</p><h4>How it runs (full rules)</h4><ul><li>Roll initiative if anyone acts. Gobbet\'s modifier is +1.</li><li>On each odd round Gobbet swipes a snack at random (d8) and changes. Players can steer it three ways: <b>Feed It</b> (adjacent, an action, no roll), <b>Rig the Snack</b> (Sleight of Hand DC 12, within 10 ft of the cart), or <b>Lullaby</b> (DC 10) to put it to sleep before feeding it.</li><li>If a form drops to 0 HP, Gobbet falls asleep. No death. Feed it the pie and it wakes as the key.</li><li>When the key forms, a creature picks it up (free object interaction) and puts it in the keyhole. The door swings open. Gobbet pops back, burps, and falls asleep content.</li></ul>'
 + '<h4>Gobbet (full stat block)</h4>' + GOBBET_BLOCK
 + '<h4>The forms</h4>' + table(['Snack', 'Form', 'AC', 'HP', 'Speed', 'What it does'], GOBBET_FORMS)
 + '''<h4>Clue ladder (the party never has to fight)</h4><ol>
<li>The door frame is carved with limes, and a pie tin with a ring of green rind sits on a shelf. Anyone can notice it.</li>
<li>A sign in Gran\'s hand on the pantry wall: "GOBBET'S MEALS. He becomes what he eats. The little door wants a KEY. Be kind to him." (The card is in the Print section.)</li>
<li>Katara can match the rind in the pie tin to the carved limes with Nature or Investigation, DC 10: it is a lime pie.</li>
<li>Mamma Mia\'s hint, if they got the pizza.</li>
<li>You, if they are stuck: "What kind of pie has a door thing in its name?"</li></ol>
<h4>Ways to make it easier or harder</h4><ul>
<li><b>Shorter:</b> forms last only until the next swipe, and Gobbet naps after any hit.</li>
<li><b>Sillier:</b> every form speaks in its own voice. The chicken only clucks, and the baby says "goo" mid-sentence.</li>
<li><b>Safer:</b> skip the damage. Every attack becomes a nudge, and the saves become funny, not painful.</li>
<li><b>Harder:</b> remove Gran\'s sign. They must figure out the pun from the lime carvings and the rind alone.</li></ul>
<p><b>Rules moments:</b> initiative and rounds. Help (a second creature gives advantage on the Sleight of Hand). Saves against the Sneeze and Confetti. Free object interactions (picking up the key).</p>
<p><b>Rewards:</b> 40 gp in the teapots on the shelves. A snack from Gran\'s cart: any food the party likes. If the party wants Gobbet as a pet, say yes.</p>''' + branch([
    ['They feed it only the pie', 'The key forms at once. Skip the fight. Applaud the cleverness.'],
    ['They never swipe, they just fight', 'It naps at 0 HP and they can then feed it the pie. Nobody gets hurt badly.'],
    ['They feed it something silly (hot pepper)', 'Sneeze. Everyone laughs. Move on.'],
    ['They lose track of what is what', 'Pizza Mamma Mia hints. Or Gran\'s sign appears again.'],
    ['They try to pick the lock', 'It is a magic lock. DC 18 Thieves\' Tools opens it, but Gobbet is hurt and cries. The key way is kinder.']])
 + '<h3>Finale: The Kettle Kitchen and the pseudodragon <span class="tag">25 to 30 min</span></h3>' + img('E7-The-Pseudodragon', 'The pseudodragon', 'half')
 + read('The kitchen smells of burnt sugar. A blue dragon the size of a housecat sits on a pile of sugar cubes and teaspoons, wings half out, looking suspicious. A voice in your head says, "Mine."')
 + npc('The pseudodragon', 'E7-The-Pseudodragon', 'The teahouse\'s guardian', 'To keep the teahouse and everything in it. It thinks they are all its treasure.', 'Telepathic. Short, proud thoughts: "Mine." "Sugar." "Go away." "...Stay?"', 'Wings half open, tail curled around a teaspoon.', 'It has been alone since Gran left. It is lonely and does not want to admit it.')
 + '''<p>1 pseudodragon, 50 XP: Easy. Telepathic.</p><ul>
<li><b>Social route.</b> Insight DC 10 shows it is lonely. Persuasion DC 13 with a gift (a new teaspoon, a sugar cube). It stays as the house\'s guardian.</li>
<li><b>Fight route.</b> Quick and silly. It only stings if grabbed or cornered (Con DC 11, poisoned for an hour; unconscious if the save fails by 5 or more, then it wakes after a minute). A Lullaby (DC 10 Performance or Animal Handling) calms it.</li></ul>
<p><b>Motive.</b> Gran left, and it decided the teahouse and everything in it is its treasure. It will not admit it is lonely. <b>What it wants:</b> to keep what is its own, and for someone to stay. <b>What ends it.</b> <b>Social:</b> Insight DC 10, then Persuasion DC 13 with a gift. <b>Physical:</b> half HP and it flees to the sugar hoard. <b>Other:</b> a teaspoon trade, or Gran\'s name.</p>
<h4>Props in the kitchen</h4><ul><li><b>The sugar hoard.</b> A thrown cube pulls it off the pile for a round (disadvantage on its attacks).</li><li><b>The tea trolley.</b> Roll it across the room as a rolling distraction.</li><li><b>The cloud.</b> It thickens in the kitchen. Dex DC 10 to stay oriented, or lose a step.</li></ul>
<p><b>Moth detail.</b> A moth wing scrap lies in the sugar hoard. <b>the second map piece</b> is under the sugar cubes.</p>
<h3>Rewards</h3><ul><li><b>the second map piece</b> under the sugar hoard.</li><li><b>Item:</b> Cloak of Billowing (common).</li><li><b>Coins:</b> 40 gp from teapots, 70 gp from the hoard, 20 gp from room 1: about 150 gp.</li><li><b>Lead:</b> a tide chart on the wall and a spiral shell on the windowsill. Held to the ear it plays a long, low song from the deep sea. This points at the Song.</li></ul>''' + img('F5-The-Listening-Shell', 'The listening shell (a handout)', 'half')
 + '<h3>The base, fully outfitted</h3><p>Landing, Lounge, Kettle Kitchen, Tea Table for eight, four hammock bedrooms, a bath with a cloud steam room, Cloud Garden, Spout Forge on the Spout Deck, Lid Loft library with a telescope. It floats, so it can move to a new berth if the party wants. Gobbet naps by the pantry door.</p><p class="small"><b>Spotlight.</b> Katara: Gobbet\'s food cards. Gabrielle: the lead shell and the hoard. Levi: Lullaby and the pseudodragon, especially if his book is about dragons.</p><p><b>Owner and gift.</b> Gran\'s note says "Do not sell!", so she cannot give it away. <b>If it is the first house:</b> she arrives by balloon at the full moon (tonight, in the wrap-up). She is too old for the cloud, and she asks the party to keep it "on loan" until she is back. She keeps her old room. <b>If it is a later house:</b> it is hers again. She gives a tea blend for each PC (a minor boon of your choice) and a guest key.</p>'
 + '<p class="small"><b>Bastion note:</b> Library (Lid Loft), Garden (Cloud Garden), Smithy (Spout Forge).</p>' + branch([
    ['They never fix the valve', 'The house drifts down slowly. After a few minutes the Landing bumps the harbor wall. It is fine.'],
    ['They befriend the pseudodragon first', 'It gives them the hoard and Gran\'s secret: "Back at the full moon."'],
    ['Levi\'s book is about dragons', 'He gets advantage on Persuasion with the pseudodragon. A reunion with a book is a good beat.']]))

L5 = sec('c5', '7.5 The Stranded Galleon (a ship that talks back)', img('A5-The-Stranded-Galleon', 'The Stranded Galleon, Capstan Point') + listing_head([
    ['Wonder', 'The Hammer (deep under a mountain forge). Map dot: a cross.'],
    ['Map pieces', 'The same two Session 3 pieces (see the reveal artifact).'],
    ['Bryan\'s lie', 'A retired sea captain. Free if you clear the crew.'],
    ['The truth', 'Captain Hollis Quill never retired. He sailed out in the skiff and is alive, stranded on an island across the sea with a damaged boat. The ship has been waiting for him.'],
    ['Evidence', 'An unfinished letter on the captain\'s desk: "Back by midsummer. Keep the Gull ready." His coat hangs on its hook. The parrots repeat Bryan\'s lines, which proves Bryan has been aboard.'],
    ['Shape', 'Deck by deck, with a crew that repeats everything it hears.']]) + '''
<h3>Arriving</h3>''' + read('A three-masted galleon sits tilted on the cliff top, held by anchor chains driven into the rock. A gangplank runs out over the edge to nothing. The sails hang like old laundry, and something up in the rigging screams "PIECES OF EIGHT!"')
 + '<p>Bryan stays at the foot of the gangplank with the wagon. "I\'ll mind the horse. Ships make me queasy."</p>'
 + '<h3>Room 1: The Cabin Lock (Word Lock: RUNES) <span class="tag">10 to 15 min</span></h3>' + img('D3-The-Cabin-Lock', 'The cabin lock: five dwarven rune stones')
 + '<p>The great cabin door has five stone slots with dwarven runes. <b>Dormir can read them: each rune is a letter.</b> A line is carved above:</p>' + read('<i>What the shipwright cut to keep the sea honest.</i>')
 + '<p>This is the Amberspire script, so it is Gabrielle\'s spotlight. Levi can help guess.</p>' + hints('"What are the marks the dwarves carve called?"', '"It starts with R."', 'RUNES.')
 + '<p><b>Reward:</b> the door opens. The chart chest holds <b>the first map piece</b> and 20 gp. The captain\'s coat and the unfinished letter are here too.</p>'
 + '<h3>Room 2: The Parrots on the Main Deck <span class="tag">15 to 20 min</span></h3>' + read('The main deck is a tangle of rope and sunlight. Bright, loud parrots hang in the rigging. As you step on, one of them says in a man\'s cheerful voice, "I\'ll mind the horse!" Another shrieks, "A real gem!"')
 + npc('The parrots', 'E9-The-Parrots', '2 swarms of ravens (reskinned)', 'Company. They have repeated whatever they hear for months.', 'They mimic the last voice they heard, loudly and badly. A parrot learns a PC\'s catchphrase and repeats it at the worst time.', 'Dive-bomb and flap whenever anyone climbs the rigging.', 'They have heard Bryan many times: "Two pieces! Guarded! SEND THE HEROES!" in his own voice. Let Katara put that together. It is a very direct clue, so hold the third line ("SEND THE HEROES!") until the end of the crawl. Early on they say only "I\'ll mind the horse!" and "A real gem!".')
 + '''<p>2 swarms of ravens (as parrots). 100 XP raw, 150 adjusted: Easy.</p><ul>
<li><b>Calm route.</b> Crackers from the galley and Animal Handling DC 12. A Ranger can use Speak with Animals to get a straight answer.</li>
<li><b>Fight route.</b> Burning Hands, Faerie Fire. Each swarm has 24 HP.</li></ul>
<p><b>Motive.</b> The captain left months ago, and the parrots repeat whatever they hear because nobody else answers. <b>What they want:</b> company. <b>What ends it.</b> <b>Social:</b> crackers and Animal Handling DC 12. <b>Physical:</b> a swarm at half HP scatters. <b>Other:</b> ring the ship\'s bell. They repeat the sound and settle.</p>
<h4>Props on the deck</h4><ul><li><b>The crackers.</b> Toss them. A swarm chases them and has disadvantage on attacks until the end of its next turn.</li><li><b>The rigging.</b> Swing across (Acrobatics DC 10) to reach a swarm or dodge it.</li><li><b>The ship\'s bell.</b> An action to ring it. The parrots echo it and calm for a round.</li></ul><p>40 gp in the galley biscuit barrel. Short rest here.</p>
<h3>Finale: The Flooded Hold <span class="tag">25 to 30 min</span></h3>''' + img('E8-Old-Bilge', 'Old Bilge', 'half')
 + read('The hold is dark and wet, and the water sloshes at your knees. A crack in the hull opens onto a tide pool. Something large and orange-brown watches from it with one big eye. Near the keel, an anvil with a dwarven mark gleams under the dripping lamps.')
 + npc('Old Bilge', 'E8-Old-Bilge', 'A giant octopus, the ship\'s lonely pet', 'Company, and fish.', 'Never speaks. Tentacles tap in patterns: two taps for "yes."', 'Curls a tentacle around any shiny thing, including the party\'s gear, very gently.', 'It guards the anvil and a moth-wing scrap in its den. It was a friend of the captain.')
 + '<p>1 giant octopus, 200 XP: Easy. Tentacles reach 15 ft and grab (escape DC 13; a friendly Bilge grabs gently and does no damage). Ink cloud once.</p><ul>'
   '<li><b>Friend route.</b> Animal Handling DC 13 with a gift of fish from the galley, or Speak with Animals. A grabbed octopus can be soothed.</li>'
   '<li><b>Trick route.</b> Lure it back to the tide pool, or shut a hatch so it cannot reach the party (Athletics DC 13).</li>'
   '<li><b>Fight route.</b> It is in 3-foot water (difficult terrain for the party). It ink-clouds and retreats at half HP.</li>'
   '<li><b>Shove or grab</b> is the lesson here: let Levi try a Grab contest on a tentacle.</li></ul>'
 + '<p><b>Motive.</b> Old Bilge guards the captain\'s anvil because it was his friend, and it clutches shiny things because they remind it of him. <b>What it wants:</b> fish and company. <b>What ends it.</b> <b>Social:</b> a gift of fish plus Animal Handling DC 13. <b>Physical:</b> half HP and it inks and retreats. <b>Other:</b> a thrown shiny draws a tentacle away, or a hatch is shut.</p><h4>Props in the hold</h4><ul><li><b>The hatch.</b> Athletics DC 13 shuts it so Bilge cannot reach the party.</li><li><b>The fish barrel.</b> Roll it toward the tide pool to lure Bilge off.</li><li><b>A thrown shiny.</b> One tentacle wraps it and Bilge has disadvantage on its next attack.</li><li><b>The lamps.</b> Douse them and the hold goes dark. Everyone without darkvision has disadvantage on attacks.</li></ul>'
 + '<p><b>Moth detail.</b> Old Bilge clutches a moth-wing scrap. <b>the second map piece</b> is in its den among shiny things. The anvil\'s maker\'s mark is Amberspire, and Dormir recognizes it.</p>' + img('F6-The-Anvil-Mark', 'The anvil\'s maker\'s mark (a handout)', 'half')
 + '<h3>Rewards</h3><ul><li><b>the second map piece</b> in the octopus\'s den.</li><li><b>Item:</b> Cap of Water Breathing (uncommon).</li><li><b>Coins:</b> 40 gp in the biscuit barrel, 90 gp in the den, 20 gp from room 1: about 150 gp.</li><li><b>Lead:</b> the Amberspire maker\'s mark on the anvil. This points at the Hammer.</li></ul>'
 + '<h3>The base, fully outfitted</h3><p>Main Deck with a hanging herb garden, Great Cabin (table for ten), Galley, four cabins, two baths, Crow\'s Nest and Chart Room, Hold for storage, Shipwright\'s Forge in the hold with a lit forge and a dwarf-made anvil. The Stubborn Gull sailed up a storm tide and will not go back down.</p><p class="small"><b>Spotlight.</b> Katara: the parrot clues and the unfinished letter. Gabrielle: the runes and the Amberspire anvil. Levi: the octopus (a Grab on a tentacle) and the crackers.</p><p><b>Owner and gift.</b> <b>If it is the first house:</b> a tern lands with a letter from Captain Quill, who is alive and wants the Gull kept ready by a crew he trusts. <b>If it is a later house:</b> he returns by rowboat and gives a sea chart, passage on the Gull and a hammock key.</p>' + img('B5-Galleon-Great-Cabin', 'The Great Cabin (the base interior)', 'half')
 + '<p class="small"><b>Bastion note:</b> Armory or Barrack (Great Cabin and cabins), Smithy (Shipwright\'s Forge), Storehouse (Hold).</p>' + branch([
    ['They solve the lock without Dormir', 'It works. The runes look like letters if you squint. Dormir\'s check gives advantage.'],
    ['They fight Old Bilge', 'It inks and retreats at half HP, then sulks. It forgives after fish.'],
    ['They let the parrots out', 'They fly off and return at dinner time.'],
    ['They ask what the captain looked like', 'The parrots, in the captain\'s voice: "Fair winds!" Cryptic and warm.']]))

BRYAN = sec('bryan', '8. Bryan and the wagon', '''
<p>Bryan is one of the Hawk\'s moths and a paid spy. If the hat comes off early or he cracks before the finale, use the unmasking ladder in Scene 5 (bluster, a little truth, all of it). He never enters a listing, which is why he needs the party. He is greedy, not cruel, and he can be flipped. He knows his "client" only as a winged stranger who pays well and never signs a name. He does not know who the Hawk was, so nothing about the Breaking is at risk.</p>
<h4>His slips and lies</h4>''' + table(['Listing', 'What the slip says', 'What exposes it'], [
    ['Lantern House', 'The harbor authority owns it. The stamp is misspelled "Authroity."', 'Brass plate, the keeper\'s log, Investigation on the slip.'],
    ['Thimble Cottage', 'A retired seamstress moved to the country.', 'Letters, calendar, scissors, the Teaspoon.'],
    ['Old Gnarl Treehouse', 'A wizard moved away years ago.', 'Sorrel, who has been there since it was an acorn.'],
    ['Cloud-Moored Teahouse', 'A tea merchant tired of the wind.', 'Gran\'s note pinned in the kitchen and the pseudodragon.'],
    ['Stranded Galleon', 'A retired sea captain.', 'The unfinished letter, the coat and the parrots.']]) + '''
<h4>Bryan\'s cover lines</h4><ul><li>"The deed passed through the harbor office. I only deal with the agent."</li><li>"Paperwork mix-up. It happens. A real gem still."</li><li>"I will have the owner send a note. Tomorrow. First thing."</li><li>If challenged by a kid: "Families. They change their minds."</li></ul>
''' + img('M1-Brinny', 'Brinny, the wagon horse', 'half') + '''<h4>When the wagon comes in</h4><p>It is there from the start, not a surprise. It first appears at the end of Scene 5, before any crawl: Bryan drives the party to the chosen house with Brinny pulling the cart. At every crawl Bryan stays at the foot of the building with the wagon and the horse (he never enters). The wagon is a side thread during the crawl and the main event after it. Order: arrival ride, a quick look after room 1 or the break if someone is curious, then the full search after the finale or whenever the hat comes off.</p>
<h4>The wagon: three visits</h4>''' + table(['Visit', 'What they see', 'Check'], [
    ['Arrival', 'A cart marked "Listington Properties," Brinny the sarcastic horse, crates tied with string and tagged.', 'None'],
    ['After room 1 or the break', 'Tags name addresses the party has not visited, so Bryan has been inside the outer rooms of all five.', 'Investigation DC 12'],
    ['After the finale', 'A moth-stamped coin in the horse\'s feedbag, dust on the seat, a hatbox of spare hats, a lock stamped with a small moth.', 'Perception or Investigation DC 13']]) + '''
<h4>The wagon search (Hidden Objects, 6 items of proof)</h4>''' + img('C3-Bryans-Wagon', 'Print this scene. Items: Bryan\'s hat, a moth coin, his receipt book, a moth luggage tag, a little glass bottle, his smoky lantern.')
 + '<p><b>Optional finds (prizes), spoils from a spy:</b> purple amethyst crystals (5 gp), a set of silver spoons in a brass dish (10 gp) and a brass astrolabe on the crate (20 gp).</p>'
 + table(['Item', 'Where (DM key)', 'What it proves'], [
    ['The big hat with a gold moth pin on its band', 'Under the red rug (upper center).', 'He wears one like it. Inside the lining is a sleeve for antennae. Dust on the brim.'],
    ['A moth-stamped coin', 'On the red rug at the bottom center.', 'Matches the coins Pocket got from the hollow brick, and the horse\'s feedbag.'],
    ['Bryan\'s receipt book', 'On the cream cloth at the right.', 'Lists all five addresses with notes: "inner rooms, two pieces, guarded."'],
    ['A moth luggage tag', 'Hanging on the big crate (right of center).', 'Stamped with the same tiny moth as the coins. Ties the goods to the Hawk\'s mark.'],
    ['A little glass bottle', 'Down low, far left, corked.', 'Grey moth powder, the same dust as on the hat brim.'],
    ['Bryan\'s smoky lantern', 'Hanging from the post (upper right).', 'Scratched with five tally marks, one per house, glass dusty grey. He burns it at night to call moths in.']])
 + img('P8-Bryans-Receipt-Book', 'The receipt book (paper text on the Storybook)', 'half') + img('P9-Moth-Coin-and-Tag', 'The moth coin and tag', 'half') + '<p><b>The reason for the search:</b> they need proof before he can talk his way out. The receipt book points the party at the other four listings.</p>'
 + '<h4>The confrontation (after the boss and the map pieces)</h4><p>Bryan arrives to "congratulate" them and asks for "the paperwork" (the map pieces). He makes three claims, and one contradicts the receipt book (see Appendix C). "I never set foot inside any of those houses." "The harbor office gave me the keys." "I have never met the owners." Three outcomes, and more than one may happen:</p>'
 + img('M2-Bryan-Unmasked', 'Bryan unmasked: the hat comes off', 'half') + table(['Route', 'What happens'], [
    ['<b>A. Unmask</b>', 'He bargains. Greedy, not cruel, and he can be flipped into a double agent who feeds the Hawk false reports. He sweats and fiddles with the hat.'],
    ['<b>B. Chase</b>', 'He bolts down Wobble Lane. Athletics, Acrobatics or Stealth. Use the same chase steps as Pocket (crowd, tray, ladder). A Grab ends it.'],
    ['<b>C. Fight</b>', 'A Spy (CR 1, 200 XP) plus one swarm of insects reskinned as moths (CR 1/2, 100 XP): 300 raw, 450 adjusted, Medium. He flees at half HP. The moths are scenery.']])
 + '<p>If he escapes, the Hawk learns what the party knows. If flipped, he feeds false reports.</p>'
 + '<h4>The wagon hoard (finale reward)</h4><p>Tagged goods from all five listings (about 36 gp each), 120 gp of moth-stamped coins, a Bag of Holding, 2 Potions of Healing, a 1st-level scroll (Feather Fall) and the receipt book. About 300 gp plus the items. The receipt book points the party at the other four listings.</p>'
 + npc('Bryan Listington (stat reference)', None, 'Spy + swarm', 'To keep the party working.', 'Bright. "Real gem." Never plain.', 'The hat.', 'See Appendix A for stat blocks.'), open_=False)

WRAP = sec('wrap', '9. Wrap-up: settling in, the base and the six Wonder leads (2:50 to 3:00)', '''
<h4>Order and timing (10 minutes)</h4>''' + table(['Time', 'Beat'], [['2:50', 'The gift and the deed (2 min). Bryan and the wagon are already settled.'], ['2:52', 'Welcome Home card, with the per-PC questions asked as they fill it in (3 min)'], ['2:55', 'The crate and the Wonder Map reveal (3 min)'], ['2:58', 'Pick a lead. Optional moth stinger. (2 min)']]) + '''
<h4>Bryan and the wagon</h4>
<p>If the hat came off, Bryan is gone by morning and the wagon, Brinny and the hoard are theirs (Brinny stays with the base). If he was never exposed, he drives off with a cheerful "Lovely doing business!" and the receipt book stays with him. If he flipped, he leaves a note with the winged stranger\'s last known stop.</p>
<h4>Claiming the base</h4>
<p>Whichever house they cleared <b>first</b> is theirs, as a gift from its owner (see Section 7, who owns it). For the Lantern House, a gull lands on the wagon with a letter from the Thornwhistles: they cannot come back, and they want the light kept by people who answered. Hand over the listing card as a deed, with the letter as a handout. Any later house goes back to its owner, with a reward and a guest key. It is fully outfitted: four bedrooms, kitchen, dining, parlor, library, baths, a lit forge, storage, outdoor space. Nothing to buy. Read the "base" blurb from that crawl.</p>
<p><b>Base comfort (house rule).</b> A long rest at the base gives each PC a d4 bless: add 1d4 to one attack roll, ability check or saving throw before the next long rest. Once used, it is gone.</p>
<h4>"Welcome Home" (the base card)</h4>
<p>Hand out the card. The players claim a room and fill in "Our home is called ____." Let them name it. (Print: the Welcome Home card in Table Props.)</p>
<h4>One small beat per PC (ask, never answer)</h4>''' + table(['PC', 'Ask'], [
    ['Judy (Katara)', 'What does she notice about this place that someone from the North Pole would? What does she do first?'],
    ['Dormir (Gabrielle)', 'The first night, she lights the forge. What does she make with the Starsilver, and who is it for?'],
    ['Levi', 'Where is his corner of the new home, and what is the first thing he puts in it?']]) + '''
<h4>The crate and the Wonder Map reveal (2:55 to 3:00)</h4>''' + img('M4-Crate-From-Home', 'The crate from home', 'half') + img('M3-Two-Torn-Map-Pieces', 'The two torn map pieces', 'half') + '''
<p>That evening, a crate arrives from Judy\'s parents. They could not come themselves: the shop is full of people asking for the heroes. It holds old books and maps with handwritten notes tucked inside, and a map frame with ten empty pockets and the Star already inked in. A scrap of paper on top says, in a careful hand: <b>"You have been in the paper. Here is what the Lyceum would say if the Lyceum could agree."</b></p>
<p><b>The reveal.</b> Open the Wonder Map Reveal on a screen (the Interactive tools box) and press "Session 3 reveal", or hand out the Wonder Map print page 1 as the frame. Let the players lay in the two pieces they found. Two fit. Eight stay fogged. Say: "Two fit. There are eight more." Ask Katara what she notices. One piece shows Baldur\'s Gate. The other shows a dark ring and a spiral mark.</p>
<p><b>Accepted mismatch.</b> The map always shows the Horn ring and Baldur\'s Gate, whichever house they cleared, while the house\'s own lead points at a different Wonder. Say it plainly: the map shows where the Wonders are, and the house lead is a separate clue about which one to follow.</p>
<p><b>The symbols.</b> Each lead card is marked on old maps with a symbol (spiral, circle with a dot, diamond, triangle, wave, cross), so the table can match a mark on the map to a Wonder. Do not hand out the partner pairs.</p>
<p><b>Optional stinger (30 seconds).</b> One moth lands on the Horn ring and leaves a faint dust print on the paper. Say nothing. Ask what they do.</p>
<h4>Pick a lead</h4>
<p>Hand out the six lead cards. Ask: <b>"Which of these do you want to follow next?"</b> The table decides. Whatever they pick is Session 4. They can only choose one, and the others stay out there.</p>''' + table(['Wonder', 'Rumor', 'Where', 'Next step'], [
    ['The Horn', 'It grants wishes. Some say three.', 'Last seen with a moth-winged stranger who keeps getting away.', 'Find out where the stranger goes when he is not causing trouble.'],
    ['The Star', 'It holds all the wonder in the world.', 'Mr. Claus keeps it. He will not say where.', 'A visit to the North Pole, or a letter to Santa.'],
    ['The Vial', 'A vial said to hold a single moment, and make time wait for it.', 'Last heard of in the Feywild. Nobody has seen it.', 'Ask someone who knows the Feywild.'],
    ['The Seed', 'It becomes whatever it is told to become.', 'A grove in the Feywild that regrows overnight.', 'Find a way into the grove.'],
    ['The Hammer', 'What it strikes becomes real.', 'Dwarven stories place it deep under a mountain forge.', 'Ask Dormir\'s family.'],
    ['The Song', 'Nobody who hears it can say no.', 'Sailors say it comes from the deep sea.', 'Find someone who has been underwater and come back.']]) + '''
<p>Which leads are warm depends on the base: the Lantern House (six marks, moths: the Horn and the Hawk), Thimble Cottage (a stopped clock: the Vial), Old Gnarl (seed packet, grove: the Seed), Teahouse (listening shell: the Song), Galleon (Amberspire mark: the Hammer). The Star is the one with a name and a known holder. Do not reveal the Breaking. Do not reveal who the Hawk was.</p>
<p><b>Clue D</b> was planted in the Gate &amp; Ledger (the unicorns calmed once the stranger left) and in the finale of the chosen house (the creatures settle once the moths leave). If the table connects it, say yes.</p>
<h4>The next four houses</h4><p>Bryan\'s receipt book (if recovered) or Squawk\'s gossip points at the four other addresses. They are still there, with the same creatures and the same map pieces. Run them in later sessions as side adventures or when the table asks.</p>
<h4>After the session (fill in)</h4><ul><li>Which base did they choose?</li><li>What did the table guess about the moths, the six marks, or the clock?</li><li>Which Wonder lead did they pick?</li><li>Did anyone connect that the creatures calmed when the Hawk left?</li><li>What did Katara name Judy\'s parents, and did the table accept their offer to research?</li><li>What did Levi choose, and what did he name his character?</li><li>Judy\'s subclass:</li><li>Anything the players invented that is now canon:</li><li>Previously (for Session 4): "The party cleared ____ and made it home. Its owner, ____, gave it to them because ____. Two pieces of an old map fit together, and a moth watched. The crate from Judy\'s parents offered six leads, and they chose ____."</li></ul>''', open_=False)

PARTS = BRYAN + WRAP
