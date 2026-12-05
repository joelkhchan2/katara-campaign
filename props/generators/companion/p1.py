"""Part 1: run sheet, opening monologue, scenes 1 to 5."""
from h import *

RUN = sec('run', '0. Run sheet (read this first)', '''
<div class="grid2">
<div class="box"><h4>The table</h4><ul>
<li>Level 3. 2014 rules. About 3 hours with a 15-minute break. Katara and Gabrielle choose their level 3 options before the session.</li>
<li><b>Katara</b> plays Judy (elven fighter, Christmas elf). <b>Gabrielle</b> plays Dormir (mountain dwarf Light cleric). <b>Levi</b> (9, new) plays a new character picked from a sheet. Lyric and Priscilla sit this one out.</li>
<li>Nobody dies. At 0 HP a character falls asleep ("unconscious saves"). Keep fights short and clever.</li>
<li>Gabrielle coaches Levi quietly without taking his turn. Ask her before you start.</li>
</ul></div>
<div class="box"><h4>The story in six sentences</h4><ol>
<li>The Hawk's moths hid or lost pieces of a search map at five odd houses in Baldur's Gate.</li>
<li>Bryan Listington, a cheerful real estate agent, is a mothkin and the Hawk's paid spy. He cannot enter the houses' inner rooms, so he needs heroes to clear them.</li>
<li>The party needs a home, so Bryan offers five listings. They pick one and clear it. That is the price.</li>
<li>Each house has two map pieces, found after the boss. Only the chosen house's pieces are found this session.</li>
<li>The cleared house becomes their fully outfitted permanent base. The other four houses wait for later.</li>
<li>Judy's parents send a crate of Wonder leads, and the table picks what to chase next.</li></ol></div>
</div>
<h4>Timeline (3 hours)</h4>''' + table(['Time', 'Beat', 'Section'], [
    ['0:00 to 0:10', 'Setup. Levi picks a sheet. (Katara and Gabrielle choose their level 3 options before the session.)', '<a href="#scene1">Scene 1</a>'],
    ['0:10 to 0:15', 'Previously, opening monologue, then Katara describes the shop in a sentence.', '<a href="#opening">Opening</a>, <a href="#scene1">Scene 1</a>'],
    ['0:15 to 0:35', 'Levi walks in for a book. Squawk delivers the Gate &amp; Ledger and the news while Pocket steals the book and the chase runs.', '<a href="#scene2">Scene 2</a>'],
    ['0:35 to 0:45', 'Dormir and the Starsilver, then the crowd.', '<a href="#scene3">Scene 3</a>'],
    ['0:45 to 0:55', 'The family huddle in the back room.', '<a href="#scene4">Scene 4</a>'],
    ['0:55 to 1:05', 'Bryan and the five slips. The party chooses. (Optional: a quick shop.)', '<a href="#scene5">Scene 5</a>'],
    ['1:05 to 1:45', 'The crawl: rooms 1 to 4 (word lock, encounter, hidden objects, Gobbet), in any order after room 1, with a trap before rooms 2 and 4. Checkpoint: not in room 4 by 1:35? Skip Trap 2.', '<a href="#crawls">Crawls</a>'],
    ['1:45 to 2:00', 'Break (the short rest before the boss).', ''],
    ['2:00 to 2:30', 'Boss fight in the main bedroom (needs the key), then both map pieces.', '<a href="#crawls">Crawls</a>'],
    ['2:30 to 2:50', 'Bryan at the gate: unmask, chase or fight.', '<a href="#bryan">Bryan</a>'],
    ['2:50 to 3:00', 'Claiming the base, then the parents\' crate and the six Wonder leads.', '<a href="#wrap">Wrap-up</a>']]) + '''
<div class="dial"><b>If you run long:</b> cut the crowd beat, trim the huddle to the offer alone, make room 2 a quick skirmish, skip the wagon search and let the receipt book do the talking, skip the shop, run only the first trap in the house, and skip the flavor rooms.</div>
<h4>Previously (read aloud right after setup, before the opening monologue)</h4>''' + read('Last time you flew to the North Pole, where the reindeer had gone wild and Santa had gone missing. You found him in a bunker, but the moth-winged stranger called the Hawk got away again. Dormir came home with a piece of the Star\'s silver. And now everyone in Baldur\'s Gate knows your names.') + '''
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
    ['Saving throws', 'The two traps in every house (a different ability each time), then wasp poison or a sneeze', '"Something is happening to you. Roll to resist."'],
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
 + read('Lately the whole city is talking about one thing. Last winter, a few unlikely heroes saved a very famous man from a very cold place. Two of them have been sleeping in the stockroom of a small shop on Wobble Lane.')
 + img('G5-Wrapped-and-Read', 'Beat 5: Wrapped and Read') + read('The shop is called Wrapped and Read. Every book on every shelf wears a ribbon, because the family that runs it cannot help themselves. It is usually a quiet shop. Today the line to get in runs out the door and halfway down Wobble Lane. Somewhere in it a man is selling glitter off a tray and swearing it is real unicorn.')
 + '<p><b>Then stop and ask Katara:</b> "You walk into your family\'s shop. What is the first thing anyone sees?" One or two sentences is plenty (see <a href="#scene1">Scene 1</a>).</p>'
 + dm('<b>Why this works.</b> Dragons, magic and the Feywild are things this table already likes. The monologue ends on a small, funny, real place so the first decision is Katara\'s, not yours. If anyone fidgets, skip the dragon paragraph and the magic paragraph. Beats 1, 4 and 5 are enough.'), open_=True)

S1 = sec('scene1', '2. Scene 1: Setup and the shop (0:00 to 0:15)', '''
<h4>Before the session (send these a few days ahead)</h4><ul>
<li><b>Katara</b> picks Judy\'s level 3 path: Champion (simple and strong), Battle Master (tricks and maneuvers) or Eldritch Knight (a little magic).</li>
<li><b>Gabrielle</b> sets Dormir\'s level 3 spells (second-level slots).</li>
<li>That leaves Levi\'s sheet as the only live setup.</li></ul>
<h4>Setup at the table (0:00 to 0:10)</h4><ul>
<li><b>Levi</b> picks a pre-built sheet (see the Print section). Walk him through the one-page card. He answers three things: what is your name, what do you look like, and what are you hoping to find in Baldur\'s Gate? Do not decide for him.</li>
<li>Ask Gabrielle to coach Levi quietly without taking his turn.</li>
<li>Print or open: the Gate &amp; Ledger (one copy). Keep the Wonder Map and the five listing cards face down.</li>
<li>Then read "Previously" (in the run sheet) and the opening monologue.</li></ul>
<h4>The shop, in a sentence (0:10 to 0:15)</h4>
<p>The monologue ends on one question to Katara: <b>"You walk into your family\'s shop. What is the first thing anyone sees?"</b> One or two sentences is plenty. Whatever she says is true. If she is keen, one optional follow-up: "Who is behind the counter?" Then move on. This is not a questionnaire.</p>''' + read('Wrapped and Read smells of paper and too many people. The queue runs out the door and halfway down Wobble Lane. Near the front, someone you have never seen is edging toward the shelves, looking for something.') + dials(
    'Skip the follow-up and go straight to Levi.', 'Whatever Katara describes, a ribbon is stuck to it.', 'A customer asks Judy where the "good stuff" is and will not accept "shelves."'), open_=False)

S2 = sec('scene2', '3. Scene 2: Levi, Squawk and Pocket (0:15 to 0:35)', '''
<p><b>Goal:</b> three things happen at once. Levi shops for a book. Squawk delivers the Gate &amp; Ledger and the news. Pocket steals Levi\'s book and a chase starts. Judy and Dormir are in the shop and can join the chase or stay and listen. Squawk flies alongside shouting gossip, so everyone hears it either way.</p>
<h4>Step 1: Levi\'s entrance (2 minutes)</h4>''' + read('The bell above the door clinks. Someone new reaches the front of the queue, looks at the ribbon and the noise and the two of you, and says, "Is this where I can find a book?"')
 + '''<ul>
<li>"What does your character say first?" (Stimulus, not script.)</li>
<li><b>"What kind of book are you looking for? Pick any topic you like."</b> His topic sets his book (table below).</li>
<li>Optional: "Why are you in Baldur\'s Gate?" Offer ideas only if he wants them: looking for something he lost, following a rumor, looking for work, new in town and needs a place to sleep. He chooses or invents.</li></ul>
<p>Judy\'s parents wave him to a shelf and pull a book. Levi holds it and reads the title aloud (you choose the title to match his topic).</p>
<h4>Levi\'s topic and his book</h4>
<p>Whatever topic Levi picks, the shop has a book on it. The book is a small tool: <b>once during the crawl, Levi can recall one fact from his book</b> and take advantage on one check. Let him tell you when.</p>''' + table(['Topic Levi picks', 'The book', 'Where it helps'], [
    ['Dragons', '<i>A Gentle Guide to Small Dragons</i>', 'Teahouse finale: the pseudodragon is lonely and loves sugar. Persuasion or Animal Handling.'],
    ['Sea monsters, ships', '<i>Tentacles and Tides</i>', 'Galleon: Old Bilge is gentle. Fish is a gift.'],
    ['Birds or animals', '<i>Feathers of the Coast</i>', 'Lantern House: the giant eagle guards a nest and understands Common. Raven swarms like shiny things.'],
    ['Trees, plants, bugs', '<i>The Honey Wars</i>', 'Treehouse: wasps hate smoke and love honey. Shriekers hate bright light.'],
    ['Knights, weapons, smithing', '<i>Iron and Fire</i>', 'Cottage: the rust monster hates a bucket of nails more than it hates you.'],
    ['Magic, wizards', '<i>Common Tricks of Uncommon Wizards</i>', 'Any crawl: an item or trap is probably magic. Arcana advantage.'],
    ['Puzzles, riddles, mysteries', '<i>Locks, Lies and Ledgers</i>', 'Any Word Lock: one free hint.'],
    ['Food, cooking', '<i>The Fussy Cook</i>', 'Teahouse: every food does something odd. One of them opens doors. Gobbet.'],
    ['Maps, treasure', '<i>The Mapmaker\'s Margin</i>', 'The Wonder Map: Levi spots the jagged seam shapes. Advantage on matching map pieces.'],
    ['Anything else', 'You decide', 'Make it fit the first room that matters.']]) + '''
<h4>Step 2: Squawk lands (1 minute)</h4>''' + read('Something fat and grey crash-lands on the windowsill, knocks over a jar of ribbon, and straightens his satchel. He has a rolled newspaper in his beak like a cigar. He drops it on the counter, fluffs up his chest, and says, "You are welcome. Do I get a crumb, or do I have to editorialize?"')
 + npc('Squawk, the gossip pigeon', 'E1-Squawk-the-Pigeon', 'Delivers the Gate &amp; Ledger',
       'Crumbs, credit, and the first word on everything. He thinks he is a journalist.',
       'Pompous and breathless, like a man reading out a very important rumor. Calls everyone "my dear." Ends gossip with "you did not hear it from a pigeon."',
       'Fluffs his chest feathers before every big reveal and cocks one eye wide.',
       'He sees everything from the rooftops and misses nothing, but he gets numbers wrong. He does not know Bryan is a spy.')
 + '''<p>He reads the headline in his big voice: "SANTA SAFE! HEROES MOBBED!" He slaps the paper into Katara\'s hands (print: Gate-and-Ledger.pdf, one color page, one copy; it is general city news with pictures and does not say the heroes need a home). Then he starts on the real news. And that is when the book goes missing.</p>
<h4>Step 3: Pocket strikes (the chase begins)</h4>''' + read('Levi\'s hand is on the book. Then it is not. A small figure in a patched coat with too many pockets ducks out of the crowd and snatches it. He is already halfway to the door. A glitter tray goes flying. Ribbon streams behind him like a flag.')
 + npc('Pocket', 'E2-Pocket', 'Ten-year-old book thief',
       'Two coppers a book, so the kids in Bread Alley can eat. He does not want trouble.',
       'Quick and defensive. Says "Not me" even when he is holding the book. Talks fast when scared, slow when he starts to trust someone.',
       'Pats his pockets whenever he is lying. All of them.',
       'Someone he never saw leaves coins in a hollow brick on Wobble Lane, with a little moth stamped on each coin and a note asking for books about the Six Wonders or the Lyceum. He does not know why. If treated kindly, he will tell: "Coins. With a bug on them. Left in the wall." This is a fair clue to Bryan: the wagon holds coins with the same stamp.')
 + '''<h4>The chase with Squawk\'s news (about 10 to 12 minutes)</h4>
<p>It is a scene, not a fight. Pocket moves through three obstacles. Each success is one step closer, and two successes end the chase. A failure adds a funny complication and never hurts. <b>Levi leads.</b> Judy and Dormir can chase, use the Help action, or stay and listen. Squawk flies above the crowd and shouts one burst of news at each obstacle. Whatever Levi\'s topic is, give Squawk a rumor about it.</p>''' + table(['Obstacle', 'Ways through', 'Check', 'If it goes wrong', 'Squawk\'s burst (see the news table)'], [
    ['The crowd by the door', 'Squeeze through, jump the counter, call out "Stop that kid!", climb the shelf', 'Athletics, Acrobatics or Persuasion DC 10', 'A customer in the way. Pocket gains a step.', 'Burst 1: the dragon (fun) and the moths (<b>must say</b>).'],
    ['The glitter tray', 'Leap it, catch it, slide on the glitter, trip him with the tray', 'Dexterity DC 10, or Sleight of Hand to catch the tray', 'You are covered in glitter (advantage on Stealth: nobody, ever, will lose you).', 'Burst 2: the odd houses (<b>must say</b>) and the pirates (fun).'],
    ['The ladder and the high shelf', 'Climb, cut him off, call the owl (Ranger bird), hurry the other way', 'Athletics DC 12, or Stealth to get above him', 'Pocket reaches the window. One more try in the lane.', 'Burst 3 (only if the chase goes on): the glitter and the cloud giant\'s cat.']]) + '''
<div class="rules"><b>Rules moment:</b> Shove or Grab Pocket (Athletics contest). He is Medium, so it works. A Grab ends the chase.</div>
<h4>Squawk\'s news</h4>
<p>None of the fun items are planned. They give the world some size for players who are new to it. If the table bites on one, say "maybe someday" and add it to the lead list. Do not stat anything. <span class="tag">MUST</span> items are the clues. Deliver them by Burst 2, or right after the catch if the chase ends early.</p>''' + table(['Squawk says', 'Type', 'Use'], [
    ['"My dears, the mountains yonder! A dragon as long as a river barge, asleep on a hill of gold. Three knights went up. They came back with sunburn and opinions."', 'Fun', 'Echoes the monologue. A dragon with a hoard is the dream for new players.'],
    ['"And moths! Big ones, round the lighthouse and four other places. Moths do not come to cliffs in winter. I have eyes."', '<span class="tag">MUST</span> clue', 'The Hawk\'s moths at the five addresses.'],
    ['"The odd houses are the talk of the rooftops: the lighthouse somebody lights at night, the teapot sinking an inch a minute, the galleon that swears in a man\'s voice."', '<span class="tag">MUST</span> clue', 'Pre-echoes three listings. The man\'s voice is Bryan\'s, repeated by the parrots.'],
    ['"Pirates have taken the elven isles to the south! The elves are furious, but politely."', 'Fun', 'A far-off adventure hook.'],
    ['"The glitter is sugar. I would know. I ate some. You did not hear it from a pigeon."', 'Comic', 'A beat for Levi.'],
    ['"A cloud giant parked his castle over the river and is asking if anyone has seen his cat. It is the size of a barn."', 'Fun', 'Wonder with a joke in it.'],
    ['"A wizard\'s tower got up in the night and walked three streets. It is standing in the bakery queue. The baker is thrilled."', 'Fun', 'Extra, after the catch or for a crumb.'],
    ['"The island in the bay blinked. Three fishermen planted a flag on it and it sneezed."', 'Fun', 'Extra, after the catch or for a crumb.'],
    ['"The unicorns went calm the moment the winged one left. Nobody is saying that part loudly."', 'Clue D', 'Also in the paper. Say it if no one reads that line.'],
    ['"Did you hear Santa kept the Star? In a bunker? Behind a door? Pigeons do not do bunkers."', 'Recap', 'A Session 2 hook.']])
 + '''<p><b>The crumb.</b> Squawk gives one burst per obstacle for free. Anyone who tosses him a crumb or a compliment gets one extra rumor from the "extra" items, and Squawk likes that person from then on. If nobody does, nothing breaks.</p>
<h4>When they catch him</h4>
<p>Pocket drops the book. His eyes are wet, his hands are shaking. Ask Levi: <b>"What do you do?"</b> Let him decide. Then offer options through the table.</p>''' + table(['They...', 'Pocket...'], [
    ['Are kind, give him food or a coin, ask why', 'Tells the truth: two coppers a book, a coin with a moth on it, a brick in the wall. Offers to run errands. He returns later as the base\'s errand runner and a friend.'],
    ['Insight DC 10', 'He is hungry and scared, not mean. His coat has a bakery\'s flour on it.'],
    ['Persuasion DC 12', 'Same as kind, faster.'],
    ['Intimidate him', 'He gives the book back and runs. He comes back later, wary, or as a rival. Say yes to a second chance if someone earns it.'],
    ['Let him go with the book', 'Squawk finds him later and Pocket returns it himself, embarrassed. He becomes a fan.'],
    ['Haul him to the City Watch', 'The Watch is too busy with the queue. A Watchman waves them off: "Not today."']]) + '''
<h4>Back to the Gate &amp; Ledger (about 5 minutes)</h4>
<p>Back in the shop, ask Katara to read the Sightings box and the scholar\'s answer aloud. Then ask the table: <b>"What do you notice?"</b> Wait. Silence is fine.</p>''' + table(['What they might catch', 'What to do'], [
    ['The Sightings box lists five addresses that match the five classifieds.', '"Good eyes." Say yes. They may suspect Bryan before he arrives. That is fine: see Scene 5.'],
    ['The unicorns calmed when the stranger left (Clue D).', 'Say yes. The Hawk\'s creatures settle when he leaves. This pays off in every finale.'],
    ['The scholar says the six "may once have been one powerful artifact."', 'Say "the Lyceum rarely agrees." Do not confirm. This is the only hint toward the Breaking.'],
    ['The hydra correction.', 'Comic. The horse wore a coat. Let Katara enjoy it.'],
    ['Nobody notices anything.', 'Ask: "Where is that lighthouse?" Or: "What kind of stranger trails moths?"']])
 + '<p><b>If they ask who the moth-winged stranger is:</b> they already know: the Hawk. Say yes.</p>' + img('F1-The-Gate-and-Ledger-Engraving', 'The Wobble Lane queue (the engraving in the paper)') + '''
<h4>Handing Levi the thread</h4>
<p>Judy\'s mother (or father) says, "He has nowhere to sleep, that one. Come into the back." That is how Levi gets pulled into the huddle. Ask Katara and Gabrielle: <b>"Does Judy or Dormir invite him along?"</b> Their choice. If they hesitate, a parent speaks for the kid: "A young person with quick hands and a kind face. We have a spare corner and a lot of questions."</p>
<h4>Why Levi stays (reasons the party can give, never scripted)</h4><ul>
<li>He caught the thief and the book. He is brave and useful.</li>
<li>He is on his own and has no place to sleep, and the party is about to have a big place.</li>
<li>He is good at the thing the party needs: whatever his class is. Say it out loud: "That is what we need."</li>
<li>The Hawk\'s coin clue is something he brought into the story. It is his lead.</li></ul>'''
 + img('G6-Pocket-the-Book-Thief', 'Pocket in motion (the shop chase)') + dials(
    'Two bursts of news, then the chase ends on the second success. Read the Sightings box and move on.', 'Squawk commentates the chase like a sports announcer and awards points for style.', 'Pocket doubles back and takes the Ledger too. Squawk is outraged.')
 + branch([
    ['Judy and Dormir stay behind', 'Squawk follows Levi and shouts the news at him. The two at the shop get the Ledger and the bursts second-hand when Levi returns. Do not punish a shy kid.'],
    ['Levi does nothing and watches', 'Judy or Dormir can chase. Pocket comes back to Levi on his own later.'],
    ['They catch him immediately', 'Skip the obstacles. Deliver the two MUST items, then go to "When they catch him."'],
    ['Pocket gets away', 'Squawk drops by the base door later with Pocket in tow.'],
    ['They ask what the book is worth', 'Two silver. The ribbon is worth more.']]), open_=False)

S3 = sec('scene3', '4. Scene 3: The Starsilver and the crowd (0:35 to 0:45)', '''
<p><b>Goal:</b> give Gabrielle a Starsilver moment, let the crowd feel real, and give the chase time to settle into a shared memory. Keep it quick.</p>
''' + read('Back inside, the shop smells of paper and spilled glitter. On the counter, a small lump of silver metal is warm to the touch.')
 + '''<h4>Gabrielle and the Starsilver</h4>
<p>Ask: <b>"What did Dormir do with the Starsilver since you got back from the North Pole?"</b> Let her answer fully. Offer hooks, never assumptions: Did she carry it? Try to shape it? Keep it from anyone? Show it to her family? Whatever she says is true.</p>
<p>Then offer: <b>"Do you want to look at it closely?"</b> She can roll any of these:</p>''' + table(['Check', 'DC', 'What Dormir learns'], [
    ['Arcana', '10', 'Starsilver is magical metal. It holds an enchantment well, so it can be <b>used to craft magic items</b>. A smith with the right tools could build something that carries the Star\'s wonder.'],
    ['Arcana', '15', 'Item-making with it is slow and needs a proper forge. It reacts to strong magic nearby: it warms, and it hums faintly.'],
    ['Investigation', '12', 'The warmth is not even. It is a little warmer when she turns toward the shop door. (The hat moth is in the street. See below.)'],
    ['Insight', '13', 'She trusts the metal. It does not feel hostile. It feels like it is waiting for something.'],
    ['Any check, failure', '', 'She learns it is warm and interesting. A smith at the Amberspire would know more.']])
 + dm('<b>DM option: Starsilver warms near moth magic and wonder.</b> It is warm now because the Hawk\'s hat moth is outside in the queue (Bryan has not come in yet). It warms again at each map piece and whenever Bryan is close. This is a fair clue Gabrielle can find if she asks "Does it change?" Use it only if the table is stuck on who the spy is. This is a default, not canon. Cancel it if it makes Bryan too easy.')
 + '''<h4>The crowd (a few minutes)</h4>
<ul><li><b>The glitter seller.</b> Swears it is real. It is sugar. (If Squawk already said so, he is delighted.)</li>
<li><b>A reporter</b> with a tiny pencil keeps asking for a quote. This is Nosey Nora, whose byline is on the paper. She is a cameo, not a character: one question, asked twice.</li>
<li><b>A child</b> holds up a ribbon and asks Judy to sign it.</li>
<li><b>Favor seekers.</b> A woman asks which of the heroes finds lost things. A man wants them to look at his roof. Plant this lightly. It pays off in Scene 4.</li>
<li><b>A man</b> asks Dormir if she is "the dwarf with the hammer."</li>
<li><b>The crowd energy:</b> friendly, curious, a little pushy. Nobody is dangerous.</li></ul>
<div class="rules"><b>Rules moment:</b> getting the crowd to settle is a Persuasion or Intimidation check (DC 10). "Roll a d20, add the number on your sheet, beat my number." Success: the door closes for a minute. Failure: more glitter in the air.</div>''' + dials(
    'Skip the crowd and go straight to Starsilver.', 'Glitter falls on everyone like snow.', 'The reporter will not leave without a quote and follows Judy to the back room.')
 + branch([
    ['Dormir tries to work the Starsilver now', 'No forge here. She can inspect it, not shape it. Let her feel the need for one. That is why a forge in the base matters.'],
    ['Katara makes the shop a mess', 'Say yes. It makes the Pocket chase funnier in the retelling.'],
    ['They ask what the Starsilver is worth', 'Not for sale. Maybe 100 gp as a raw bar. As item-making metal, much more.']]))

S4 = sec('scene4', '5. Scene 4: The family huddle and the base (0:45 to 0:55)', '''
<p><b>Goal:</b> the players brief Levi, the shop gets interrupted again and again so the party feels why it needs a base of operations, each player names one thing a home must have, and Bryan arrives. No new clue. The Breaking, Linden and Elowen stay GM only.</p>
''' + read('The shop door shuts and the noise drops to a mutter. Judy\'s parents wave you into the back room, past a counter piled with ribbon and unsold books. One of them sets a kettle on, the other counts heads, and the count comes out one higher than it should.')
 + npc('Judy\'s parents', None, 'Ex-Christmas elves, shopkeepers',
       'Keep the shop open and keep Judy safe. They are proud of her and will not say so first.',
       'Parent A corrects the newspaper out loud ("Three hundred? It was a hundred and ten."). Parent B answers every question by pulling a book off a shelf. Swap the voices if Katara\'s choices fit better.',
       'Parent A re-ties ribbon on everything within reach. Parent B pushes up their glasses when worried and pretends not to be.',
       'They have every book in Baldur\'s Gate and a cousin at the Lyceum. They know more than they say about the Wonders and have already started asking.',
       '<p><b>Names:</b> ask Katara once, "What does Judy call them?" Whatever she says is what everyone calls them. Until she answers, say "Judy\'s mother" and "Judy\'s father." If she wants one parent only, or other relatives, say yes. Record the names after the session.</p>')
 + '''<h4>Beat 1: Levi\'s briefing (3 minutes)</h4>
<p>Ask Levi: <b>"What do you want to know?"</b> Katara and Gabrielle explain in their own words: who the Hawk is, what the Horn and the Star do, what happened at the North Pole. The parents only correct numbers. Levi may ask anything. Say yes to every guess and do not answer "why six, and why now."</p>
<h4>Beat 2: the knocking (3 minutes)</h4>
<p>This is the proof that the shop cannot be a base. Every minute or so, someone knocks at the back door or puts a face against the window. Each interruption is thirty seconds. Players can answer or let a parent handle it. Nothing can be solved right now. Use two or three:</p>''' + table(['Who', 'What they want', 'A parent says'], [
    ['A woman with a goat on a lead', '"Which one of you finds lost rings? Mine is somewhere in the harbor." (It is on her finger.)', 'Parent B hands her a pamphlet. "Wrong shop. Wrong shop. Try the Watch."'],
    ['A baker in a floury apron', '"A wizard\'s tower walked into my bakery queue and will not leave. Can the heroes talk to it?"', 'Parent A: "That is the fourth tower this week."'],
    ['A man in a coat of pockets', '"Rumors, one copper each. Pirates, a dragon, a cloud giant\'s lost cat. I will trade for a new one."', 'Parent B: "Everyone wants to sell us gossip or ask for help."'],
    ['A child at the window', '"Is it true the dwarf has a hammer? Can I hold it?"', 'Parent A: "Not today, sweetheart."']])
 + '''<p>After the last knock, one parent counts them off: "That is the eleventh today."</p>
<h4>Beat 3: the parents\' point (2 minutes)</h4>
<p>The parents say it plainly. <b>"This is a bookshop. We cannot sell a book in this. And you cannot plan anything with a line out the door."</b> Then: <b>"You need a base of operations. Somewhere with a door that locks, a place to sleep, a table for visitors, and room for what you find. We cannot be that and a shop."</b> Levi has nowhere to sleep, and nobody wants to leave him on the floor. They add: <b>"You be the heroes. We will find out what the Six Wonders are and where they might be. We write, you adventure."</b> They mention a cousin at the Lyceum who might know what the scholar meant.</p>
<p>The players accept, haggle or ask for something specific. Ask Levi directly: <b>"Do you want to go with them?"</b> His choice. If a player says they do not want a base, say yes and ask, "Then where does everyone sleep tonight?"</p>
<h4>Beat 4: what does a home need? (3 minutes)</h4>
<p>Ask each player in turn, Levi included: <b>"What is one thing your character needs in a home?"</b> Offer ideas only if someone is stuck: a forge, a library, a lot of beds, a garden, a view, somewhere safe. Say yes to everything. All five houses are fully outfitted, so Bryan can match any wish. Write the answers down and use them in Scene 5 when he pitches.</p>
<h4>Beat 5: the moth at the window</h4>
<p>Bryan has been listening through the hat moth. Compare a passive Perception of 13, or an active Perception check at DC 13 if a player says they look at the window.</p>
<div class="dm"><b class="l">If someone notices</b>A big pale moth sits flat on the window latch, its feelers pointed at the room. When anyone moves, it flits out into the crowd. If Dormir\'s Starsilver warming option is on, the metal warms and hums for a moment. Say yes to any guess. Do not confirm who the moth belongs to.</div>
<p>Then: a tap on the glass, and a hand holding five slips of paper comes through the window, followed by a hat. (Scene 5 starts here.) The parents object: "We are closed!" Bryan: "The door was open."</p>''' + dials(
    'Skip the briefing and the knocks beyond the first two, and go straight to the parents\' point.', 'The goat gets in and eats a book. A parent weeps politely.', 'A parent will not let anyone leave until they have eaten something, and the knocking gets louder.')
 + branch([
    ['They notice the moth early', 'Say yes. Bryan says later, "Moths! The whole city is moths." They can follow it, but it vanishes in the crowd.'],
    ['A player wants to help someone at the door', 'Say yes. Thirty seconds, a funny small win, and a parent says "That is how it starts." Log it as a lead for later.'],
    ['They refuse the idea of a base', 'Say yes. Ask where Levi sleeps, and let the knocking continue until someone gives. Bryan arrives either way.'],
    ['They ask about the cousin at the Lyceum', 'The cousin is "somewhere in the stacks and rarely answers mail." Katara can name them. No new information now.']])
 + dm('<b>Where it pays off.</b> The crate in the closing beat is the parents\' first research report. They keep researching whichever Wonders the party does not chase, so the shop becomes the standing source of leads in Session 4 and beyond.'))

S5 = sec('scene5', '6. Scene 5: Bryan, the five slips, and the choice (0:55 to 1:05)', '''
<p><b>Goal:</b> introduce Bryan as a friendly salesman, pitch five houses quickly, match the pitch to the wishes from Scene 4, let the party choose, and get them into the wagon with Brinny. Bryan is a spy, but they should like him first. Plan the time as: entrance and pitches 4 minutes, Insight 1, the choice 3, the ride 1. If the hat comes off, see the table below.</p>
''' + read('A hand holding five slips of paper comes through the back window, followed by a hat, followed by a man who seems to be a little smaller than the hat. "Bryan Listington, Listington Properties. Word is you need a home, and I have five real gems."')
 + npc('Bryan Listington', 'E3-Bryan-Listington', 'Real estate agent (secretly the Hawk\'s spy)',
       'To sell something, anything, to the town\'s most famous heroes. Secretly, to get the party to clear all five houses so he can collect the map pieces for his client.',
       'Bright, fast, a salesman. Calls everything "a real gem" and every problem "a small complication." Never answers a hard question with a plain answer.',
       'Keeps adjusting a hat that is far too big. A little grey dust on the brim.',
       'He is a mothkin. The hat hides his antennae. A moth hidden in the hat listens for him. He never enters a listing: "I\'ll mind the horse," "I\'m allergic to perspective." The truth is the inner rooms will not open for him, and he does not know why. He overheard the huddle through the hat moth. He knows his client only as a winged stranger and has never heard the name Hawk.')
 + '''<h4>The pitch (about 4 minutes)</h4>
<p>Hand Levi the five slips to deal out, or open the Listington Properties flip-through (the Interactive tools box) on a tablet so everyone can swipe. Bryan gives each house a one-liner. The slips carry the words the players hold. The right-hand column is what is actually there, and Bryan never says it aloud.</p>''' + table(['House', 'Bryan\'s pitch', 'The slip says', 'What is really there (DM)'], [
    ['<b>The Lantern House</b>', '"A lighthouse! Light! Heat! Very romantic. The birds come at no extra charge."', 'Small complication: some birds. Owner: the harbor authority.', 'Five giant crabs, then ravens and a protective giant eagle. The six marks and the keeper\'s log.'],
    ['<b>Thimble Cottage</b>', '"Cozy. Tiny. Roomy. Pick two."', 'Small complication: the pantry is full of tea things. Owner: a retired seamstress.', 'Flying swords (the Teaspoon Brigade), then a rust monster in the smithy.'],
    ['<b>Old Gnarl Treehouse</b>', '"Natural light! Natural everything! The plants are included. The wasps are a feature."', 'Small complication: wasps. A dryad has views. Owner: a wizard who moved away.', 'Awakened shrubs, giant wasps and a shrieker. Sorrel the dryad has been there since it was an acorn.'],
    ['<b>The Cloud-Moored Teahouse</b>', '"Views! Floats! No neighbors! The kettle whistles all by itself."', 'Small complication: a hungry pantry and a small dragon. Owner: a tea merchant.', 'Gobbet, the shape-changing pantry. A lonely pseudodragon. The house is sinking an inch a minute.'],
    ['<b>The Stranded Galleon</b>', '"Own a ship. Skip the sea. I get seasick even on land."', 'Small complication: the parrots talk. Owner: a retired sea captain.', 'Parrots that repeat Bryan\'s own lines, then Old Bilge the octopus in the flooded hold.']])
 + '''<h4>Use the wishes from Scene 4</h4>
<p>Each player named one thing a home needs. Bryan answers each one out loud, and every wish can be met because all five houses are fully outfitted. Pitch the house that fits it best, and say "I am sure it can do that" to anything odd. After the choice, work their exact words into the room descriptions and the base description.</p>''' + table(['If they asked for', 'Bryan points at'], [
    ['A forge or workshop', 'All five have one, lit and ready.'],
    ['Books or a library', 'Reading Room (Lantern), Reading Loft with rolling steps (Cottage), Crown Library (Treehouse), Lid Loft (Teahouse), Chart Room (Galleon).'],
    ['Lots of beds or room', 'Four bedrooms in every house. The Cottage is bigger inside than out.'],
    ['A garden or plants', 'The Treehouse (everywhere), the Cloud Garden (Teahouse), the Conservatory (Cottage), the herb deck (Galleon).'],
    ['A view', 'Lantern lamp room, the Teahouse lounge, the Galleon\'s crow\'s nest.'],
    ['A boat or water', 'The Lantern\'s private dock and sea cave, or the Galleon.'],
    ['Animals or company', 'Birds at the Lantern, the dryad at the Treehouse, a small shy resident at the Teahouse.'],
    ['Safe, cozy or hidden', 'The Cottage (tiny outside, huge inside) or the Treehouse rope bridges.'],
    ['Food or a big kitchen', 'The Kettle Kitchen (Teahouse), the long kitchen (Cottage), the galley (Galleon).']])
 + '''<h4>Insight and Investigation</h4><ul>
<li><b>Insight DC 10:</b> Bryan is selling hard. He is nervous when asked about owners.</li>
<li><b>Insight DC 13:</b> he is hiding a "small complication" he calls small because it is not.</li>
<li><b>Investigation DC 12 on the Lantern House slip:</b> the harbor authority stamp is misspelled "Authroity."</li>
<li><b>Dormir\'s Starsilver:</b> if you use the warming rule, it warms as he comes close and the warmth centers on his hat.</li></ul>
<h4>The deal</h4>
<p>"Whatever you choose, the owner will give it away free if the creatures are cleared. That is the price." <b>"One at a time. The rest will keep."</b> Bryan wants all five cleared eventually, so he plans to offer them again. If they ask to pay, a fair price is about 250 gp, and they do not have it. If they ask why Bryan does not clear them himself: "Insurance. And allergies."</p>
<h4>Choosing (about 3 minutes)</h4><ul>
<li>Let each player say which slip calls to them and why. Ask: "What worries you?"</li>
<li>Say yes to every reason. Do not steer.</li>
<li>When they are ready, count three and everyone points at their top choice at once. If there is a tie, Levi breaks it.</li>
<li>Whatever they choose first holds <b>the same two map pieces</b>, found after the boss. Use the Wonder Map Reveal when they find them.</li></ul>
<h4>If they suspect Bryan already (the sightings, Pocket\'s moth coin, the Starsilver, the moth)</h4>
<p>Say yes. They can play along ("keep your friends close"), ask pointed questions, or follow him. Bryan stays cheerful and lies cleanly: "Everyone wears a hat." He cannot be caught on anything yet. Proof comes from the wagon and the receipt book (see <a href="#bryan">Bryan</a>). If they noticed the moth in Scene 4, he says, "Moths! The whole city is moths."</p>
<h4>If the hat comes off, or Bryan cracks early</h4>
<p>Any of these can expose him: Sleight of Hand DC 13 to flick the hat off (DC 11 if someone Helps or distracts), a Grab, Mage Hand, a gust, or Levi simply asking to try it on. Brinny can knock it off with her tail for an apple, no roll. A failed try is funny, not punished: "A family heirloom!" and the hat slips a little lower.</p>''' + read('The hat comes off. Two long feathery antennae spring up like startled eyebrows, and a puff of grey dust drifts off his hair. Under his coat something pale and papery rustles and goes still.')
 + '''<p><b>Being a mothkin is not the crime. Being paid to lie is.</b> Keep that clear for the kids. Bryan goes down a ladder as pressure builds. Move him one rung per good argument, one clue, or one successful check.</p>''' + table(['Rung', 'What Bryan does and says', 'Opens with'], [
    ['1. Bluster', 'Panics, then spins it: "Mothkin! Yes! Do you know how hard it is to get a loan with antennae? This changes nothing about my houses." He cups the hat over the moth: "If you must shout, shout quietly."', 'The hat coming off.'],
    ['2. A little truth', '"Fine. I have a client. A winged one. Never signs a name. Pays in coin with a moth on it. The client wants two pieces of an old map from every address, and the inner rooms will not open for me. I do not know why. I have tried."', 'Insight, Persuasion or Intimidation DC 12, or any piece of evidence.'],
    ['3. All of it', 'Hands over the receipt book and says the client will send moths to collect the pieces by dusk. "I do not know the name. I never did. Please do not tell the client." He now knows he is in trouble with both sides.', 'DC 15, the receipt book, or two pieces of evidence.']])
 + '''<p><b>Then he does one of these.</b> Let the table choose how to handle it.</p>''' + table(['He...', 'What happens'], [
    ['Bargains', '"The houses are real. The loot is real. You get a home. Do the work, and I will tell you everything at the gate." He still wants the pieces.'],
    ['Flees', 'He bolts. Brinny will not move: "I do not run, hon. He does not pay me enough." Use the Pocket chase steps (crowd, tray, ladder). A Grab ends it.'],
    ['Flips', '"Fine. I work for you now. Do I get a dental plan?" He feeds the client false reports. He is greedy, not cruel.'],
    ['The moth escapes', 'The hat moth flies off to the client. The Hawk now knows the party has seen Bryan unmasked. Save this as a later complication, not a punishment.']])
 + '''<p><b>What changes if he is exposed early.</b> The houses still need clearing, and Bryan still stays outside. The parrots, the Teaspoon and the other evidence still work. The wagon search becomes optional bonus loot: Bryan hands over the receipt book to save himself, and Brinny says, "Go on. I will supervise from over here." The confrontation after the finale becomes a conversation about what to do with him (Unmask, Chase or Fight, as written in the Bryan section).</p>
<h4>Brinny and the ride (1 minute)</h4>''' + read('Bryan\'s wagon waits at the curb, and a very large grey horse turns her head to look at you. She has the expression of someone who has been waiting for forty minutes. "Oh, wonderful," she says. "Customers."')
 + npc('Brinny', None, 'Bryan\'s wagon horse (she talks)',
       'Oats, an apple, and for this to be over by dinner.',
       'Flat, bored and dry. "Wonderful." "Thrilling." "No, please, take your time, I love waiting." Treats everyone as a slightly disappointing coworker.',
       'Sighs through her nose and glances at the sun like she is checking a watch.',
       'She has pulled that wagon to every address and knows where Bryan goes and where he never does. She answers straight, but only sarcastically, and only when asked. She does not like Bryan, but he does feed her. Sample lines: "Go in? He never does. He minds me. I am a lot of minding." "Ask him to take the hat off. Ask him why he does not." "He talks to a moth. Sometimes it talks back. I do not ask." If a player pays an apple, she tells the truth plainly.')
 + '''<ul><li><b>The ride.</b> The wagon smells of hay and paper. Brinny sets off at a pace she calls "brisk, for someone who did not ask to be here." Bryan hums and the hat rides a little crooked. Ask who sits where.</li>
<li><b>The exit.</b> Judy\'s parents each give every player a ribbon from the shop for luck. It has no mechanical effect.</li>
<li><b>At the house.</b> Bryan stops the wagon at the foot of the approach and stays with Brinny: "I will mind the horse." Brinny: "He minds me. Barely."</li></ul>
<h4>Optional: a quick shop (5 to 10 minutes)</h4>
<p>If the table wants to buy supplies before or between rooms, run the shop in <a href="#shop">Appendix F</a>. Skip it if time is short.</p>''' + dials(
    'Skip the pitch for four houses and sell only the two they lean toward.', 'Brinny reviews each house like a restaurant critic. "Two stars. The birds were unprofessional." And no, she was not a hydra: that was a coat.', 'Bryan refuses to let the party leave until each has said what they love about the houses. The hat slips every time.')
 + branch([
    ['They refuse every house and want a different home', 'Say yes. "Everything else is a barrel." Bryan sells them on one anyway. Or they can negotiate a house, then be told the price is the same.'],
    ['They ask to speak to an owner', 'Bryan: "I will arrange it. First thing tomorrow." He never does.'],
    ['They bring Pocket', 'Say yes. Pocket rides in the wagon. He sees Bryan\'s moth coins and Brinny talks to him.'],
    ['They want to search the wagon now', 'Bryan: "Do you have a warrant? I am joking. Mostly." Early on they find only tagged crates. The full search belongs after the finale, unless he is already exposed. Brinny: "Go on."'],
    ['They ask Brinny about Bryan', 'She answers with sarcasm. Any apple gets plain answers. See her lines above.'],
    ['They choose the Galleon first', 'The carvings on the cabin door are dwarven runes. If Gabrielle asks, she can read them. Move to the Galleon crawl.']]), open_=False)

PARTS = RUN + TEACH + OPENING + S1 + S2 + S3 + S4 + S5
