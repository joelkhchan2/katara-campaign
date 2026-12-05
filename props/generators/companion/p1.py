"""Part 1: run sheet, opening monologue, scenes 1 to 5."""
from h import *

RUN = sec('run', '0. Run sheet (read this first)', '''
<div class="grid2">
<div class="box"><h4>The table</h4><ul>
<li>Level 3. 2014 rules. About 3 hours with a 15-minute break.</li>
<li><b>Katara</b> plays Judy (elven fighter, Christmas elf). <b>Gabrielle</b> plays Dormir (mountain dwarf Light cleric). <b>Levi</b> (9, new) plays a new character picked from a sheet. Lyric and Priscilla sit this one out.</li>
<li>Nobody dies. At 0 HP a character falls asleep ("unconscious saves"). Keep fights short and clever.</li>
<li>Gabrielle coaches Levi quietly without taking his turn. Ask her before you start.</li>
</ul></div>
<div class="box"><h4>The story in six sentences</h4><ol>
<li>The Hawk's moths hid or lost pieces of a search map at five odd houses in Baldur's Gate.</li>
<li>Bryan Listington, a cheerful real estate agent, is a mothkin and the Hawk's paid spy. He cannot enter the houses' inner rooms, so he needs heroes to clear them.</li>
<li>The party needs a home, so Bryan offers five listings. They pick one and clear it. That is the price.</li>
<li>Each house has two map pieces, one in room 1 and one in the finale. Only the chosen house's pieces are found this session.</li>
<li>The cleared house becomes their fully outfitted permanent base. The other four houses wait for later.</li>
<li>Judy's parents send a crate of Wonder leads, and the table picks what to chase next.</li></ol></div>
</div>
<h4>Timeline (3 hours)</h4>''' + table(['Time', 'Beat', 'Section'], [
    ['0:00 to 0:10', 'Sheets and setup. Levi picks a sheet, Katara picks Judy\'s path, Gabrielle sets Dormir\'s spells.', '<a href="#scene1">Scene 1</a>'],
    ['0:10 to 0:20', 'Opening monologue, then Squawk and the Gate &amp; Ledger.', '<a href="#opening">Opening</a>, <a href="#scene1">Scene 1</a>'],
    ['0:20 to 0:30', 'Wrapped and Read. Katara describes the shop. Dormir and the Starsilver.', '<a href="#scene2">Scene 2</a>'],
    ['0:30 to 0:45', 'Levi\'s entrance, his book, and Pocket the book thief.', '<a href="#scene3">Scene 3</a>'],
    ['0:45 to 0:55', 'The family huddle in the back room.', '<a href="#scene4">Scene 4</a>'],
    ['0:55 to 1:05', 'Bryan and the five slips. The party chooses. (Optional: a quick shop.)', '<a href="#scene5">Scene 5</a>'],
    ['1:05 to 1:40', 'The crawl: rooms 1 and 2.', '<a href="#crawls">Crawls</a>'],
    ['1:40 to 1:55', 'Break (a short rest in the fiction).', ''],
    ['1:55 to 2:25', 'The finale.', '<a href="#crawls">Crawls</a>'],
    ['2:25 to 2:45', 'Bryan at the gate: unmask, chase or fight.', '<a href="#bryan">Bryan</a>'],
    ['2:45 to 3:00', 'Claiming the base, then the parents\' crate and the six Wonder leads.', '<a href="#wrap">Wrap-up</a>']]) + '''
<div class="dial"><b>If you run long:</b> cut the crowd beat, trim the huddle to the offer alone, make room 2 a quick skirmish, skip the wagon search and let the receipt book do the talking, and skip the shop.</div>
<h4>Previously (read aloud while the Gate &amp; Ledger goes around)</h4>''' + read('Last time you flew to the North Pole, where the reindeer had gone wild and Santa had gone missing. You found him in a bunker, but the moth-winged stranger called the Hawk got away again. Dormir came home with a piece of the Star\'s silver. And now everyone in Baldur\'s Gate knows your names.') + '''
<h4>Where things stand (DM only)</h4><ul>
<li>The Hawk holds the Horn and the Vial. Santa keeps the Star. Dormir has some Starsilver. Noelle is in Christmas jail.</li>
<li>The players know there are six Wonders and what the Horn and the Star do. This session adds rumors and leads.</li>
<li><b>Never reveal:</b> the Breaking, Linden Lunaris, Elowen, or what the Vial means. The only hint is the Lyceum scholar's line in the Gate &amp; Ledger that the six "may once have been one powerful artifact."</li>
</ul>
<h4>Running a table with a 9-year-old and a 13-year-old</h4><ul>
<li><b>Short read-aloud, then "What do you do?"</b> Cut anything that drags.</li>
<li><b>Every room has more than one way through</b>: fight, talk, trick, or solve it. Katara likes clues and sarcasm. Levi needs one or two clear options.</li>
<li><b>Hint ladder on every puzzle</b>: a clue in the room, then a nudge, then the answer said plainly. A clever answer that is not the planned one still counts.</li>
<li><b>Ask before you decide.</b> "What does that look like?" Let them describe it. Never script a PC's words, choices or feelings.</li>
<li><b>Content limit:</b> magic and wonder are welcome. Nothing demonic or ghostly. Threats stay animals, fey, plants and enchanted things.</li></ul>
<h4>House rules (say them once, then use them)</h4>''' + table(['Rule', 'How it works'], [
    ['Object interactions are free', 'Drawing a weapon, opening a door, grabbing an item cost no action.'],
    ['Healing potion', 'Bonus action: roll the dice. Whole action: take the highest possible number (a potion of healing gives 10).'],
    ['Critical hit', 'Every damage die counts as its maximum, then roll the dice again and add them, plus the bonus once. Sneak Attack dice too. Example: 1d8+3 becomes 8 + 1d8 + 3.'],
    ['Shove and Grab', 'Rules as written. Each replaces one attack. Strength (Athletics) contest against the target\'s Athletics or Acrobatics. Shove: prone or 5 ft. Grab: speed 0.'],
    ['Inspiration', 'A clever idea earns it. It is one d20 roll with advantage, used any time.'],
    ['Asleep at 0 HP', 'Nobody dies this session. A hero at 0 HP falls asleep and wakes after a short rest or a healing touch.'],
    ['Base comfort', 'After a long rest at the base, each PC gains a d4 bless: add 1d4 to one attack, check or save before the next long rest. Once used, it is gone.'],
    ['DC ladder', '10 easy, 13 moderate, 15 hard, 18 very hard.']]), open_=True)

TEACH = sec('teach', '0b. Teaching map and creative moves', '''
<p>Every beat has a rules moment so Levi (and Katara) meet each basic in context. Do it, then name it in one sentence. Never lecture.</p>''' + table(['Basic', 'Where', 'How to say it'], [
    ['d20 + number vs a target', 'Starsilver check, Bryan\'s pitch', '"Roll a d20, add the number on your sheet, beat my number."'],
    ['Proficiency', 'First skill check', '"This is a thing you\'re good at, so you add a bonus."'],
    ['Advantage and disadvantage', 'Mirrors, creative plans', '"Roll two d20s and take the higher (or the lower)."'],
    ['Saving throws', 'Sneeze, wasp poison, shriek', '"Something is happening to you. Roll to resist."'],
    ['Attack, AC, damage, initiative', 'First fight', '"Roll to hit. Beat their AC. Then roll damage."'],
    ['Social encounter', 'Pocket, Bryan, Sorrel', '"You can talk, trick or fight. Which?"'],
    ['Creative problem solving', 'Nails, mirrors, sugar, food', '"How do you do that?" Reward with inspiration.'],
    ['Puzzles', 'Each listing\'s room 1', 'Hint ladder.'],
    ['Shove, Grab, Help, Ready', 'Crabs, octopus, Gobbet', '"Instead of one attack, try to push or grab."'],
    ['Short rest', 'The break', '"Take an hour. You recover some abilities."']]) + '''
<h4>Spotlight cues for Levi\'s class</h4>''' + table(['Class', 'Good moments (offer, never assign)'], [
    ['Barbarian (Eagle)', 'Shifting heavy crates, shoving a crab, the big Rage hit, the Gobbet food cart.'],
    ['Fighter (Champion or Battle Master)', 'Front-line fights, Trip Attack on the crabs, a Grab on Old Bilge, holding the pantry door.'],
    ['Rogue', 'Spotting hidden tiles (Investigation), Sleight of Hand on Gobbet\'s snack, Sneak Attack on a wasp.'],
    ['Ranger (bird companion)', 'Speak with Animals: eagle, parrots, octopus, pseudodragon. The bird scouts ahead.'],
    ['Artificer (Armorer)', 'Mending on Sir Pinchley\'s claw, Detect Magic on the spoons, a gadget idea for the mirrors.']]) + '''
<h4>Creative moves (DM card)</h4>
<p>Say "yes, and" first, then set a number. No roll if the plan is obvious. DC 10 easy, 13 moderate, 15 hard. A good plan earns advantage. Failure is funny or costs time and never hurts. A clever idea earns inspiration.</p>''' + table(['Move', 'At this table'], [
    ['Shove', 'Replaces one attack. Contest. Win: prone or pushed 5 ft. Say the numbers out loud.'],
    ['Grab', 'Replaces one attack. Contest with a free hand. Win: target is grabbed, speed 0. A grabbed crab cannot flee.'],
    ['Help', 'An ally gets advantage on the next check or attack. Ask "How do you help?"'],
    ['Ready', 'Pick a trigger and an action. "When the rust monster reaches for the nails, I drop the hatch."'],
    ['Hide and ambush', 'Stealth. An unseen attacker has advantage.'],
    ['Use the room', 'Mirrors, ropes, crates, honey, nails, cloth, chalk. DC 10 for most.'],
    ['Talk, scare, trick, bargain', 'Persuasion, Intimidation, Deception, Performance, Animal Handling. A fair offer often ends a fight.']]))

OPENING = sec('opening', '1. Opening monologue (read aloud, about 4 minutes)', '''
<p>Read this slowly. Show the picture for each beat on a tablet if you like. Pause after each paragraph and look at the table. Do not ask questions until the end.</p>
''' + img('G1-The-World-of-Faerun', 'Beat 1: the world of Faerun') + read('Imagine a world so big that nobody has seen all of it. This is Faerun. It has forests so thick the sunlight reaches the ground in coins, and mountains that poke holes in the clouds. Roads start in one kingdom and end in another, and ships leave harbor and come home with stories nobody believes.')
 + img('G2-The-Sleeping-Dragon', 'Beat 2: the sleeping dragon') + read('Under one of those mountains a dragon is asleep. It is not a storybook dragon. It is as long as a river barge, and a hill of gold glitters under its chin. Travelers walk by on tiptoe. They have learned to carry a lantern and never to cough.')
 + read('And there is magic. In Faerun magic is a little like weather. Some people can call a flame into their palm. Some can ask a tree a question and get a straight answer. Wizards build towers that lean on purpose, and nobody asks them why.')
 + img('G3-The-Feywild-Edge', 'Beat 3: the edge of the Feywild') + read('Walk far enough into the right forest and the colors start to get too bright. Flowers glow and lights follow you. The path forgets where it started. That is the Feywild, the land of the fey. People who go in come out with strange gifts and stranger debts.')
 + img('G4-Baldurs-Gate', 'Beat 4: Baldur\'s Gate') + read('At the edge of the sea, on a wide river, sits a city called Baldur\'s Gate. It has a great old wall and ships from a hundred lands. In the market, one stall will sell you a map, a loaf of bread and a rumor. Everyone here is in a hurry. Nobody can say where to.')
 + read('Lately the whole city is talking about one thing. Last winter, a few unlikely heroes saved a very famous man from a very cold place. Two of them live here, above a small shop on Wobble Lane.')
 + img('G5-Wrapped-and-Read', 'Beat 5: Wrapped and Read') + read('The shop is called Wrapped and Read. Every book on every shelf wears a ribbon, because the family that runs it cannot help themselves. It is usually a quiet shop. Today the line to get in runs out the door and halfway down Wobble Lane. Somewhere in it a man is selling glitter off a tray and swearing it is real unicorn.')
 + '<p><b>Then stop and ask Katara:</b> "You are standing in your family\'s shop. Describe it to us. What is the first thing anyone sees when they walk in?" That hands the shop to her (see <a href="#scene2">Scene 2</a>).</p>'
 + dm('<b>Why this works.</b> Dragons, magic and the Feywild are things this table already likes. The monologue ends on a small, funny, real place so the first decision is Katara\'s, not yours. If anyone fidgets, skip the dragon paragraph and the magic paragraph. Beats 1, 4 and 5 are enough.'), open_=True)

S1 = sec('scene1', '2. Scene 1: Setup, Squawk and the Gate &amp; Ledger (0:00 to 0:20)', '''
<h4>Before the scene</h4><ul>
<li><b>Levi</b> picks a pre-built sheet (see the Print section). Walk him through the one-page card. He answers: what is your name, what do you look like, and what are you hoping to find in Baldur\'s Gate? Do not decide for him.</li>
<li><b>Katara</b> picks Judy\'s path at level 3: Champion (simple and strong), Battle Master (tricks and maneuvers), or Eldritch Knight (a little magic).</li>
<li><b>Gabrielle</b> sets Dormir\'s level-3 spells (second-level slots).</li>
<li>Print or open: the Gate &amp; Ledger. Have the Wonder Map and the five listing cards ready but face down.</li></ul>
<h4>Squawk the pigeon arrives</h4>''' + read('Something fat and grey crash-lands on the windowsill, knocks over a jar of ribbon, and straightens his satchel. He is holding a rolled newspaper in his beak like a cigar. He drops it on the counter, fluffs up his chest, and says, "You are welcome. Do I get a crumb, or do I have to editorialize?"')
 + npc('Squawk, the gossip pigeon', 'E1-Squawk-the-Pigeon', 'Delivers the Gate &amp; Ledger',
       'Crumbs, credit, and the first word on everything. He thinks he is a journalist.',
       'Pompous and breathless, like a man reading out a very important rumor. Calls everyone "my dear." Ends gossip with "you did not hear it from a pigeon."',
       'Fluffs his chest feathers before every big reveal and cocks one eye wide.',
       'He sees everything from the rooftops and misses nothing, but he gets numbers wrong. He does not know Bryan is a spy.')
 + '<h4>What Squawk knows (give the highlights as a recap for the table)</h4><p>Squawk talks as long as someone feeds him a crumb or a compliment. Use as many or as few as the table enjoys. Items marked <span class="tag">CLUE</span> are true and matter later.</p>'
 + table(['Squawk says', 'Truth', 'Use'], [
    ['"Four days of queue. They sold out of ribbon on day two. Day two! The ribbon man wept."', 'Color', 'Shows how big the fuss is.'],
    ['"The glitter is sugar. I would know. I ate some. You did not hear it from a pigeon."', 'True, funny', 'Comic beat for Levi.'],
    ['"The Lyceum is at it again. Two professors threw a teapot over the Wonders. Nobody agrees on anything up there."', 'Color', 'Sets up the Lyceum cousin and the scholar line.'],
    ['"A young one has been asking after a place to sleep that is not a barrel. Not from here. Walks like they are about to be useful."', '<span class="tag">CLUE</span> true', 'Sets up Levi\'s arrival. Do not say who.'],
    ['"A fellow in a hat three sizes too big has been all over the harbor this month, looking at buildings. Never takes the hat off. Tips badly."', '<span class="tag">CLUE</span> true', 'Plants Bryan. Do not name him. If asked: "Sells houses. Has a cart."'],
    ['"Moths, my dears. Big ones. Hanging round that lighthouse and a few other places. Moths do not come to cliffs in winter. I have eyes."', '<span class="tag">CLUE</span> true', 'The Hawk\'s moths at the five addresses.'],
    ['"The odd houses are the talk of the rooftops: the lighthouse somebody lights at night, the teapot sinking an inch a day, the galleon that swears in a man\'s voice."', '<span class="tag">CLUE</span> true', 'Pre-echoes three listings. The man\'s voice is Bryan\'s, repeated by the parrots.'],
    ['"The unicorns went calm the moment the winged one left. Nobody is saying that part loudly."', '<span class="tag">CLUE</span> true', 'Clue D (also in the paper).'],
    ['"Did you hear Santa kept the Star? In a bunker? Behind a door? Pigeons do not do bunkers."', 'Color', 'Session 2 recap hook.']])
 + '''<p><b>If Levi\'s character is not in the room yet:</b> Squawk addresses the table. Levi\'s character walks in at Scene 3, so give Levi the recap right here as the player. Squawk\'s last line is: "So that is what you missed. Mostly. You did not hear it from a pigeon."</p>
<p><b>The tip.</b> Squawk wants a crumb. Whoever gives him one (any food, any coin) gets the next gossip item free. If they ignore him, he leaves in a huff and returns later at the base door with a bigger rumor. Do not let it take more than five minutes.</p>
<h4>Hand out the Gate &amp; Ledger (about 5 minutes)</h4>
<p>Give it to Katara and ask her to read the headline and the sightings box aloud. Do not explain anything. Then ask the table: <b>"What do you notice?"</b> Wait. Silence is fine.</p>''' + table(['What they might catch', 'What to do'], [
    ['The Sightings box lists five addresses that match the five classifieds.', '"Good eyes." Say yes. They may suspect Bryan before he arrives. That is fine: see Scene 5.'],
    ['The unicorns calmed when the stranger left (Clue D).', 'Say yes. The Hawk\'s creatures settle when he leaves. This pays off in every finale.'],
    ['The scholar says the six "may once have been one powerful artifact."', 'Say "the Lyceum rarely agrees." Do not confirm. This is the only hint toward the Breaking.'],
    ['The hydra correction.', 'Comic. The horse wore a coat. Let Katara enjoy it.'],
    ['Nobody notices anything.', 'Ask: "Where is that lighthouse?" Or: "What kind of stranger trails moths?"']])
 + '<p><b>If they ask who the moth-winged stranger is:</b> they already know: the Hawk. Say yes.</p>' + img('F1-The-Gate-and-Ledger-Engraving', 'The Wobble Lane queue (the engraving in the paper)')
 + '<div class="dial"><b>Shorter:</b> skip the gossip table, give two items, hand over the paper. <b>Sillier:</b> Squawk reads the glitter ad out in a dramatic voice. <b>Hotter:</b> he refuses to give up the paper until someone says he is a real journalist.</div>', open_=False)

S2 = sec('scene2', '3. Scene 2: Wrapped and Read, and the Starsilver (0:20 to 0:30)', '''
<p><b>Goal:</b> hand the shop to Katara, give Gabrielle a Starsilver moment, and let the crowd feel real. The players describe the space, so the shop becomes theirs.</p>
<h4>Katara describes the shop</h4><ul>
<li>"You are standing in your family\'s shop. What is the first thing anyone sees when they walk in?"</li>
<li>"What do the ribbons look like? Are there colors that mean something?"</li>
<li>"Where is the one corner of the shop that is yours?"</li>
<li>"What is the strangest book on the shelves?"</li>
<li>"Who is behind the counter right now, and what are they saying to the crowd?"</li></ul>
<p>Whatever she says is true. Write it down. Use it later in the base description and when the shop appears again. If she wants a parent or a cousin or a cat behind the counter, say yes.</p>
''' + read('Wrapped and Read smells of paper and too many people. Every book on the shelves has a ribbon around it, and the queue runs out the door and halfway down Wobble Lane. Someone is selling "authentic unicorn glitter" off a tray, and a reporter has pinned a customer against the poetry shelf. On the counter, a small lump of silver metal is warm to the touch.')
 + '''<h4>Gabrielle and the Starsilver</h4>
<p>Ask: <b>"What did Dormir do with the Starsilver since you got back from the North Pole?"</b> Let her answer fully. Offer hooks, never assumptions: Did she carry it? Try to shape it? Keep it from anyone? Show it to her family? Whatever she says is true.</p>
<p>Then offer: <b>"Do you want to look at it closely?"</b> She can roll any of these:</p>''' + table(['Check', 'DC', 'What Dormir learns'], [
    ['Arcana', '10', 'Starsilver is magical metal. It holds an enchantment well, so it can be <b>used to craft magic items</b>. A smith with the right tools could build something that carries the Star\'s wonder.'],
    ['Arcana', '15', 'Item-making with it is slow and needs a proper forge. It reacts to strong magic nearby: it warms, and it hums faintly.'],
    ['Investigation', '12', 'The warmth is not even. It is a little warmer when she turns toward the shop door. (The hat moth is in the street. See below.)'],
    ['Insight', '13', 'She trusts the metal. It does not feel hostile. It feels like it is waiting for something.'],
    ['Any check, failure', '', 'She learns it is warm and interesting. A smith at the Amberspire would know more.']])
 + dm('<b>DM option: Starsilver warms near moth magic and wonder.</b> It is warm now because the Hawk\'s hat moth is outside in the queue (Bryan has not come in yet). It warms again at each map piece and whenever Bryan is close. This is a fair clue Gabrielle can find if she asks "Does it change?" Use it only if the table is stuck on who the spy is. This is a default, not canon. Cancel it if it makes Bryan too easy.')
 + '''<h4>The crowd (a few minutes)</h4>''' + img('E4-Nosey-Nora-Notebook', 'Nosey Nora Notebook') + npc('Nosey Nora Notebook', None, 'Gate &amp; Ledger reporter',
    'A quote, any quote. Her editor wants a story about the heroes\' new home.', 'Loud, brisk, asks everyone the same question twice.', 'Licks the tip of a tiny pencil and keeps losing it in her hair.', 'She is the one who wrote the Sightings box. She knows five addresses and nobody believes her.')
 + '''<ul>
<li><b>The glitter seller.</b> Swears it is real. It is sugar.</li>
<li><b>A child</b> holds up a ribbon and asks Judy to sign it.</li>
<li><b>A man</b> asks Dormir if she is "the dwarf with the hammer."</li>
<li><b>The crowd energy:</b> friendly, curious, a little pushy. Nobody is dangerous.</li></ul>
<div class="rules"><b>Rules moment:</b> getting the crowd to settle is a Persuasion or Intimidation check (DC 10). "Roll a d20, add the number on your sheet, beat my number." Success: the door closes for a minute. Failure: more glitter in the air.</div>''' + dials(
    'Skip the crowd and go straight to Starsilver.', 'Glitter falls on everyone like snow.', 'Nora will not leave without a quote and follows Judy to the back room.')
 + branch([
    ['Dormir tries to work the Starsilver now', 'No forge here. She can inspect it, not shape it. Let her feel the need for one. That is why a forge in the base matters.'],
    ['Katara makes the shop a mess', 'Say yes. It makes the Pocket chase better.'],
    ['They ask what the Starsilver is worth', 'Not for sale. Maybe 100 gp as a raw bar. As item-making metal, much more.']]))

S3 = sec('scene3', '4. Scene 3: Levi arrives, the book, and Pocket the thief (0:30 to 0:45)', '''
<p><b>Goal:</b> introduce Levi through a scene where he does something useful, and give him a reason to belong in the party. Levi\'s character arrives looking for a book. A small thief snatches it. Levi helps catch him. The parents then pull him into the huddle.</p>
''' + read('The bell above the door clinks. Someone new edges through the crowd, looks at the noise and the ribbon and the three of you, and says, "Is this where I can find a book?"')
 + '''<h4>Levi\'s entrance (stimulus, not script)</h4><ul>
<li>"What does your character look like? What do you say first?"</li>
<li><b>"What kind of book are you looking for? Pick any topic you like."</b> (This is Levi\'s topic. See the table below.)</li>
<li>"Why are you in Baldur\'s Gate?" Offer ideas if he wants them: looking for something he lost, following a rumor, looking for a job, new in town and needs a place to stay. Let him choose or make something up.</li></ul>
<p>Judy\'s parents see a young stranger and wave him over to the shelf. A parent pulls a book. Let Levi hold the book and read the title aloud (you decide the title to match his topic).</p>
<h4>Levi\'s topic and his book</h4>
<p>Whatever topic Levi picks, the shop has a book on it. The book is a small tool: <b>once during the crawl, Levi can recall one fact from his book</b> and take advantage on one check. Let him tell you when. Possible topics:</p>''' + table(['Topic Levi picks', 'The book', 'Where it helps'], [
    ['Dragons', '<i>A Gentle Guide to Small Dragons</i>', 'Teahouse finale: the pseudodragon is lonely and loves sugar. Persuasion or Animal Handling.'],
    ['Sea monsters, ships', '<i>Tentacles and Tides</i>', 'Galleon: Old Bilge is gentle. Fish is a gift.'],
    ['Birds or animals', '<i>Feathers of the Coast</i>', 'Lantern House: the giant eagle guards a nest and understands Common. Raven swarms like shiny things.'],
    ['Trees, plants, bugs', '<i>The Honey Wars</i>', 'Treehouse: wasps hate smoke and love honey. Shriekers hate bright light.'],
    ['Knights, weapons, smithing', '<i>Iron and Fire</i>', 'Cottage: the rust monster hates a bucket of nails more than it hates you.'],
    ['Magic, wizards', '<i>Common Tricks of Uncommon Wizards</i>', 'Any crawl: an item or trap is probably magic. Arcana advantage.'],
    ['Puzzles, riddles, mysteries', '<i>Locks, Lies and Ledgers</i>', 'Any Word Lock or Who\'s Fibbing card: one free hint.'],
    ['Food, cooking', '<i>The Fussy Cook</i>', 'Teahouse: every food does something odd. One of them opens doors. Gobbet.'],
    ['Maps, treasure', '<i>The Mapmaker\'s Margin</i>', 'The Wonder Map: Levi spots the jagged seam shapes. Advantage on matching map pieces.'],
    ['Anything else', 'You decide', 'Make it fit the first room that matters.']]) + '''
<h4>Pocket (the book thief)</h4>''' + read('Levi\'s hand is on the book. Then it is not. A small figure in a patched coat with too many pockets ducks out of the crowd and snatches it. He is already halfway to the door. A glitter tray goes flying. Ribbon streams behind him like a flag.')
 + npc('Pocket', 'E2-Pocket', 'Ten-year-old book thief',
       'Two coppers a book, so the kids in Bread Alley can eat. He does not want trouble.',
       'Quick and defensive. Says "Not me" even when he is holding the book. Talks fast when scared, slow when he starts to trust someone.',
       'Pats his pockets whenever he is lying. All of them.',
       'Someone he never saw leaves coins in a hollow brick on Wobble Lane, with a little moth stamped on each coin and a note asking for books about the Six Wonders or the Lyceum. He does not know why. If treated kindly, he will tell: "Coins. With a bug on them. Left in the wall." This is a fair clue to Bryan: the wagon holds coins with the same stamp.')
 + '''<h4>The chase (about 5 to 8 minutes)</h4>
<p>It is a scene, not a fight. Pocket moves through three obstacles. Each success is one step closer; two successes end the chase. A failure adds a funny complication but does not hurt.</p>''' + table(['Obstacle', 'Ways through', 'Check', 'If it goes wrong'], [
    ['The crowd by the door', 'Squeeze through, jump the counter, call out "Stop that kid!", climb the shelf', 'Athletics, Acrobatics or Persuasion DC 10', 'A customer in the way. Pocket gains a step.'],
    ['The glitter tray', 'Leap it, catch it, slide on the glitter, trip him with the tray', 'Dexterity DC 10, or Sleight of Hand to catch the tray', 'You are covered in glitter (advantage on Stealth: nobody, ever, will lose you).'],
    ['The ladder and the high shelf', 'Climb, cut him off, call the owl (Ranger bird), hurry the other way', 'Athletics DC 12, or Stealth to get above him', 'Pocket reaches the window. One more try in the lane.']]) + '''
<div class="rules"><b>Rules moment:</b> Shove or Grab Pocket (Athletics contest). He is Medium, so it works. A Grab ends the chase.</div>
<h4>When they catch him</h4>
<p>Pocket drops the book. His eyes are wet, his hands are shaking. Ask Levi: <b>"What do you do?"</b> Let him decide. Then offer options through the table.</p>''' + table(['They...', 'Pocket...'], [
    ['Are kind, give him food or a coin, ask why', 'Tells the truth: two coppers a book, a coin with a moth on it, a brick in the wall. Offers to run errands. He returns later as the base\'s errand runner and a friend.'],
    ['Insight DC 10', 'He is hungry and scared, not mean. His coat has a bakery\'s flour on it.'],
    ['Persuasion DC 12', 'Same as kind, faster.'],
    ['Intimidate him', 'He gives the book back and runs. He comes back later, wary, or as a rival. Say yes to a second chance if someone earns it.'],
    ['Let him go with the book', 'Squawk finds him later and Pocket returns it himself, embarrassed. He becomes a fan.'],
    ['Haul him to the City Watch', 'The Watch is too busy with the queue. A Watchman waves them off: "Not today."']]) + '''
<p><b>Handing Levi the thread.</b> Judy\'s mother (or father) says, "He has nowhere to sleep, that one. Come into the back." That is how Levi gets pulled into the huddle. Ask Katara and Gabrielle: <b>"Does Judy or Dormir invite him along?"</b> Their choice. If they hesitate, a parent speaks for the kid: "A young person with quick hands and a kind face. We have a spare corner and a lot of questions."</p>
<h4>Why Levi stays (reasons the party can give, never scripted)</h4><ul>
<li>He caught the thief and the book. He is brave and useful.</li>
<li>He is on his own and has no place to sleep, and the party is about to have a big place.</li>
<li>He is good at the thing the party needs: whatever his class is. Say it out loud: "That is what we need."</li>
<li>The Hawk\'s coin clue is something he brought into the story. It is his lead.</li></ul>'''
 + img('G6-Pocket-the-Book-Thief', 'Pocket in motion (the shop chase)') + branch([
    ['Levi does nothing and watches', 'Judy or Dormir can chase. Pocket comes back to Levi on his own later. Do not punish a shy kid.'],
    ['They catch him immediately', 'Skip the obstacles. Go to "When they catch him."'],
    ['Pocket gets away', 'Squawk drops by the base door later with Pocket in tow.'],
    ['They ask what the book is worth', 'Two silver. The ribbon is worth more.']]), open_=False)

S4 = sec('scene4', '5. Scene 4: The family huddle (0:45 to 0:55)', '''
<p><b>Goal:</b> catch Levi up, discuss the Wonders, let Judy\'s parents offer to research, and set up the home problem. No new clue. The Breaking, Linden and Elowen stay GM only.</p>
''' + read('The shop door shuts and the noise drops to a mutter. Judy\'s parents wave you into the back room, past a counter piled with ribbon and unsold books. One of them sets a kettle on, the other counts heads, and the count comes out one higher than it should.')
 + npc('Judy\'s parents (names set by Katara)', None, 'Ex-Christmas elves, shopkeepers',
       'Keep the shop open and keep Judy safe. They are proud of her and will not say so first.',
       'Parent A corrects the newspaper out loud ("Three hundred? It was a hundred and ten."). Parent B answers every question by pulling a book off a shelf. Swap the voices if Katara\'s choices fit better.',
       'Parent A re-ties ribbon on everything within reach. Parent B pushes up their glasses when worried and pretends not to be.',
       'They have every book in Baldur\'s Gate and a cousin at the Lyceum. They know more than they say about the Wonders and have already started asking.',
       '<p><b>Names:</b> ask Katara, "What do you call your parents? Who runs the till and who runs the shelves?" Until she answers, say "Judy\'s mother" and "Judy\'s father." If she wants one parent only, or other relatives, say yes. Record the names after the session.</p>')
 + '''<h4>Beat 1: the recap, in the players\' words (3 minutes)</h4>
<p>Ask Katara first: <b>"What do you two know about the Wonders so far?"</b> Then Gabrielle adds her part (the Starsilver, Santa, the Hawk). Levi listens and may ask anything. The parents correct the paper where it got a number wrong.</p>
<h4>Beat 2: discuss (4 minutes)</h4>
<p>The parents ask, the players answer. Say yes to every guess.</p><ul>
<li>"Who has the Horn?" (The Hawk.)</li><li>"Where is the Star?" (Santa keeps it.)</li><li>"What does a moth-winged stranger want?" (Let them guess.)</li><li>"Why are there six, and why now?" (Do not answer. Let the table speculate.)</li></ul>
<h4>Beat 3: the offer (2 minutes)</h4>
<p>The parents: <b>"You go be heroes. We will find out what the Six Wonders are and where they might be."</b> The players can accept, haggle, or ask for something specific. The parents research and write. They do not adventure.</p>
<h4>Beat 4: the problem (1 minute)</h4>
<p>The parents cannot host anyone while the shop is under siege (four days and counting). The party needs a place of its own. Levi has nowhere to sleep. A hat appears through the window, followed by a man.</p>''' + dials(
    'The parents make the offer in two lines and skip the discussion.', 'One parent keeps fetching the wrong book.', 'A parent will not let anyone leave until they have eaten something.')
 + dm('<b>Where it pays off.</b> The crate in the closing beat is the parents\' first research report. They keep researching whichever Wonders the party does not chase, so the shop becomes the standing source of leads in Session 4 and beyond.'))

S5 = sec('scene5', '6. Scene 5: Bryan, the five slips, and the choice (0:55 to 1:05)', '''
<p><b>Goal:</b> introduce Bryan as a friendly salesman, hand over the five slips, run an Insight moment, and let the party choose a house. Bryan is a spy, but they should like him first.</p>
''' + read('A hand holding five slips of paper pushes through the crowd, followed by a hat, followed by a man who seems to be a little smaller than the hat. "Bryan Listington, Listington Properties. Everyone has heard you need a home, and I have five real gems."')
 + npc('Bryan Listington', 'E3-Bryan-Listington', 'Real estate agent (secretly the Hawk\'s spy)',
       'To sell something, anything, to the town\'s most famous heroes. Secretly, to get the party to clear all five houses so he can collect the map pieces for the Hawk.',
       'Bright, fast, a salesman. Calls everything "a real gem" and every problem "a small complication." Never answers a hard question with a plain answer.',
       'Keeps adjusting a hat that is far too big. A little grey dust on the brim.',
       'He is a mothkin. The hat hides his antennae. A moth hidden in the hat listens for him. He never enters a listing: "I\'ll mind the horse," "I\'m allergic to perspective." He overheard the huddle through the hat moth.')
 + '''<h4>The slips (hand over after the pitch)</h4>
<p>Each slip is an index card with a small picture, the address, a one-line pitch and a line that reads "Owner says: ..." (these are Bryan\'s lies). Hand them over one at a time. See the Print section for the cards. Bryan\'s pitch and the "small complication" for each:</p>''' + table(['Listing', 'Bryan\'s pitch', 'The small complication', 'The slip\'s "Owner says"'], [
    ['<b>The Lantern House</b>', '"A lighthouse! Light! Heat! Very romantic. The birds come at no extra charge."', 'A flock of ravens and a hungry eagle. The harbor authority wants them gone.', '"Owner: the harbor authority."'],
    ['<b>Thimble Cottage</b>', '"Cozy. Tiny. Roomy. Pick two."', 'The pantry is full of enchanted tea things, and something is eating the smithy.', '"Owner: a retired seamstress, moved to the country."'],
    ['<b>Old Gnarl Treehouse</b>', '"Natural light! Natural everything! The plants are included. The wasps are a feature."', 'Wasps in the honey room. A dryad has views on this.', '"Owner: a wizard who moved away years ago."'],
    ['<b>The Cloud-Moored Teahouse</b>', '"Views! Floats! No neighbors! The kettle whistles all by itself."', 'A very hungry pantry and one proud pseudodragon.', '"Owner: a tea merchant tired of the wind."'],
    ['<b>The Stranded Galleon</b>', '"Own a ship. Skip the sea. I get seasick even on land."', 'The parrots repeat everything, and there is something in the hold.', '"Owner: a retired sea captain. Free if you clear the crew."']])
 + '''<h4>Insight and Investigation</h4><ul>
<li><b>Insight DC 10:</b> Bryan is selling hard. He is nervous when asked about owners.</li>
<li><b>Insight DC 13:</b> he is hiding a "small complication" he calls small because it is not.</li>
<li><b>Investigation DC 12 on the Lantern House slip:</b> the harbor authority stamp is misspelled "Authroity."</li>
<li><b>Dormir\'s Starsilver:</b> if you use the warming rule, it warms as he comes close and the warmth centers on his hat. (A moth hides in the hat.)</li></ul>
<h4>The deal</h4>
<p>"Whatever you choose, the owner will give it away free if the creatures are cleared. That is the price." If they ask to pay, a fair price is about 250 gp, and they do not have it. If they ask why Bryan does not clear them himself: "Insurance. And allergies."</p>
<h4>Choosing</h4><ul>
<li>Let each player say which slip calls to them. Ask: "What do you like about it?" Then ask: "What worries you?"</li>
<li>They may argue. Say yes to every reason. Do not steer.</li>
<li>If the table cannot decide after two minutes, ask Levi to pick: he is the guest.</li>
<li><b>To see the outsides:</b> if they want to look at every house, give each a one-sentence exterior and flash the listing card. Do not spend more than a minute on each. Then choose.</li></ul>
<h4>If they suspect Bryan already (the sightings, Pocket\'s moth coin, the Starsilver)</h4>
<p>Say yes. They can play along ("keep your friends close"), ask pointed questions, or follow him. Bryan stays cheerful and lies cleanly: "Everyone wears a hat." He cannot be caught on anything yet. Proof comes from the wagon and the receipt book (see <a href="#bryan">Bryan</a>). Do not block clever play.</p>
<h4>Optional: a quick shop (5 to 10 minutes)</h4>
<p>If the table wants to buy supplies before or between rooms, run the shop in <a href="#shop">Appendix F</a>. Skip it if time is short.</p>''' + branch([
    ['They refuse every house and want a different home', 'Say yes. "Everything else is a barrel." Bryan sells them on one anyway. Or they can negotiate a house, then be told the price is the same.'],
    ['They ask to speak to an owner', 'Bryan: "I will arrange it. First thing tomorrow." He never does.'],
    ['They want to bring Pocket', 'Say yes. Pocket tags along to the gate and waits in the wagon. He sees Bryan\'s coins.'],
    ['They choose the Galleon first', 'Great. Dormir reads the runes. Move to the Galleon crawl.']]), open_=False)

PARTS = RUN + TEACH + OPENING + S1 + S2 + S3 + S4 + S5
