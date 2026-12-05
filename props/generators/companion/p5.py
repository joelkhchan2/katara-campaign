"""Part 5: characters and who is who, session summaries, links, files and assets."""
from h import *

GH = 'https://github.com/joelkhchan2/katara-campaign/blob/main/'
ART = 'https://claude.ai/artifact/'


def a(url, text):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)


def f(path, text=None):
    return a(GH + path, text or path.split('/')[-1])


PEOPLE = sec('people', 'Appendix H: The party, the players and the story so far', '''
<h4>Where things stand (Sessions 1 and 2)</h4>
<ul><li><b>Session 1, Unstable Unicorns.</b> Unstable unicorns rampaged through the Baldur\'s Gate marketplace. Judy and Dormir met fighting them, and Lyric\'s instrument shop was wrecked. Clarence, a horse in a trench coat, took them to the Stable (the Feywild unicorn court), where The Hawk had been making unicorns unstable. Princess Dicentra was freed and reunited with Clarence. The Hawk flew off with the Horn.</li>
<li><b>Session 2, The Reindeer Problem.</b> At the North Pole the reindeer went feral at night and Mr. Claus vanished with the Star. The party beat Noelle (now in Christmas jail) and The Hawk, and rescued Santa. The Hawk escaped. Santa kept the Star. Dormir received some Starsilver. The Hawk told them there are six Wonders that together can control reality. The party reached level 3.</li>
<li><b>Known Wonders:</b> the Horn (The Hawk has it) and the Star (Santa has it). The Vial is canon from your prep but not yet said at the table. GM only: the Breaking, Linden and Elowen, and who the Hawk was.</li></ul>
<h4>The party in Session 3</h4>''' + table(['Character', 'Player', 'What to know', 'Ask, never answer'], [
    ['<b>Judy</b>, elven fighter, level 3', 'Katara (13). New to the game, loves puzzles and clues.', 'A Christmas elf. Her family runs <b>Wrapped and Read</b> on Wobble Lane. Subclass not chosen yet (offer Champion, Battle Master or Eldritch Knight in plain words). Sheet: ' + f('props/session-3/Judy-and-Dormir-Sheets.pdf', 'Judy-and-Dormir-Sheets.pdf') + ' (a pencil version is ' + f('props/session-3/Blank-Character-Sheet.pdf', 'Blank-Character-Sheet.pdf') + ').', 'What does she notice that a North Pole elf would? Which subclass appeals? What does she call her parents?'],
    ['<b>Dormir Amberforge</b>, mountain dwarf Light cleric, level 3', 'Gabrielle. Experienced.', 'AC 18, speed 25, spell DC 13, spell attack +5, darkvision. Light, Guidance, Sacred Flame, Word of Radiance. Burning Hands and Faerie Fire from the domain. Family forges bright metal, and she has Starsilver. Flaw: expects people to be clear and honest. Her level 3 choices were not recorded, so check with her.', 'What does she make with the Starsilver, and for whom? What did she decide at level 3?'],
    ['<b>Levi</b>, a new character', 'Levi (9), Joel\'s nephew. First time.', 'Picks a pre-built sheet: Fighter (Champion), Fighter (Battle Master), Barbarian (Totem Warrior, Eagle), Rogue, Ranger (Beast Master, bird companion) or Artificer (Armorer). One page, big icons, one or two actions. Death saves are "unconscious saves". Sheets: ' + f('props/session-3/Starter-Character-Sheets.pdf', 'Starter-Character-Sheets.pdf') + '.', 'Name, look, what does he want? Where is his corner of the home?'],
    ['<i>Lyric Nightingale</i>', 'Priscilla (not at this session)', 'Halfling bard. Her shop was wrecked in Session 1. Leave her out of the fiction tonight or mention she is away.', '']]) + '''
<h4>Table notes</h4>
<ul><li><b>Katara:</b> give her tools she can hold (worksheet, printed lists), ask open questions, let her solve things, never talk down. Chaotic humor and sarcasm land. She likes nature facts, Miniverse, Pusheen, Avatar and volleyball as occasional winks.</li>
<li><b>Gabrielle and Priscilla:</b> know the rules cold, so do not over-explain. Give them real moments, and let Gabrielle coach Levi quietly without taking his turns.</li>
<li><b>Kid-friendly running:</b> keep momentum, skip trivial fights, offer non-combat routes, keep puzzles physical and visual with a hint ladder.</li>
<li><b>Hard rule:</b> never decide, assume or script a PC\'s choices, words, feelings or purchases.</li></ul>
<h4>People to know in Session 3</h4>''' + table(['Who', 'Role', 'Key facts'], [
    ['Judy\'s parents', 'Ex-Christmas elves, bookshop owners, researchers', 'Katara names them. They suggest the base, research the Wonders and send the closing crate. A cousin at the Lyceum. They do not adventure.'],
    ['Bryan Listington', 'Mothkin real estate agent, the Hawk\'s spy', 'Hat hides antennae. Never enters a listing. "A real gem." Greedy, not cruel, can be flipped. Brinny, his bored, sarcastic wagon horse, wants oats, an apple and to be done by dinner.'],
    ['Squawk', 'Gossip pigeon, newspaper courier', 'Delivers the Gate and Ledger. Pompous, breathless. Crumbs and credit.'],
    ['Pocket', 'Ten-year-old pickpocket', 'Steals Levi\'s book. A chase, not a fight.'],
    ['The Hawk', 'Winged mothkin villain', 'Wants all six Wonders. Has the Horn. Not seen in Session 3. Moths carry his reports.'],
    ['Clarence, Dicentra, Mr. Claus, Noelle', 'Earlier allies and villains', 'Reference only. Not in Session 3 unless a player brings them up.']]))

LINKS_SEC = sec('links', 'Appendix I: Links, print files and assets', '''
<p>Claude Artifacts are private until you share them. Print files open from the repo on GitHub (sign in as the repo owner), where each PDF has a Download button.</p>
<h4>Interactive pages (Claude Artifacts)</h4>''' + table(['Page', 'Use it for', 'Link'], [
    ['This companion', 'Everything', a(ART + 'PDZMz1Wt7PuB9PTND3EvaC', 'Open')],
    ['Listington Properties', 'Scene 5: the five listings, flip-through for the players', a(ART + 'RneykbzPqTyBB5gzPfFU6q', 'Open')],
    ['Storybook (players)', 'The session in pictures with the word locks, hidden objects and traps built in. DM mode has the hint and save buttons.', a('https://claude.ai/artifact/Vam7TQgXX79EFXgWwjkwjz', 'Open')],
    ['Hidden Objects (players)', 'Older six-item scenes: Thimble hall, Teahouse lounge, the wagon search', a(ART + 'TAiAUgJajDsgyizfnjZnBu', 'Open')],
    ['Hidden Objects (DM)', 'Answer key and hint buttons', a(ART + 'HwUEy1ByJpzjMPUzJJsi9o', 'Open')],
    ['Word Locks (players)', 'FLAME, GLADE, RUNES (QUILT and STEAM are in the Storybook)', a(ART + '7fBHUHP7mxPRHot6iCEqNM', 'Open')],
    ['Word Locks (DM)', 'Answers and hints', a(ART + 'GWVyx1fSig1Vt8uXR4YGnT', 'Open')],
    ['Feed Gobbet (players)', 'Room 4 in every house, short mode', a(ART + 'SMhV1RkwfjUe134YC7Zqd6', 'Open')],
    ['Gobbet\'s Pantry (DM tracker)', 'Full rules tracker for Gobbet', a(ART + 'TSMgVAMM9fQhFUjeSkHVVT', 'Open')],
    ['Wonder Map Reveal', 'The two found pieces and the closing reveal', a(ART + 'KGVRDfo6NX1SmmcaQ5tVt7', 'Open')],
    ['Wonder Map viewer', 'DM view of the map', a(ART + 'WRiFnatufNcXitTdbrc6W2', 'Open')]]) + '''
<h4>Print files (props/session-3/)</h4>''' + table(['File', 'What it is', 'Who gets it'], [
    [f('props/session-3/DM-Table-Card.pdf'), 'Run order, house rules, five houses at a glance, creatures, initiative tracker', 'DM only'],
    [f('props/session-3/Crawl-Guide.pdf'), 'The five crawls printed from this companion, with floor plans, traps and flavor rooms', 'DM only'],
    [f('props/session-3/Gate-and-Ledger.pdf'), 'The one-page newspaper', 'Players'],
    [f('props/session-3/Listing-Cards.pdf'), 'Five real estate flyers', 'Players'],
    [f('props/session-3/Bryan-Slips.pdf'), 'Five index card slips', 'Players'],
    [f('props/session-3/Puzzle-Deck.pdf'), 'Paper backup: five Word Locks, five Hidden Objects scenes plus the wagon, Bryan\'s claims, Gobbet snack cards', 'Players (print only what you need)'],
    [f('props/session-3/Found-Papers.pdf'), 'Keeper\'s log, brass plate, six marks, Gran\'s notes, captain\'s letters, Thimble hall table, Thornwhistle letter, seed packet, shell, anvil mark, moth coins, receipt book', 'Players, when found'],
    [f('props/session-3/Table-Props.pdf'), 'Upgrade menu, home comfort rule, the parents\' crate note, tokens', 'Players and DM'],
    [f('props/session-3/Wonder-Lead-Cards.pdf'), 'Six lead cards with map symbols', 'Players, the closing crate'],
    [f('props/session-3/Wonder-Map.pdf'), 'Page 1 player map frame (found pieces taped in), page 2 DM map, page 3 DM key', 'Players (page 1), DM'],
    [f('props/session-3/Blank-Character-Sheet.pdf'), 'Katara\'s pencil sheet, empty portrait box', 'Katara'],
    [f('props/session-3/Judy-and-Dormir-Sheets.pdf'), 'Prepared sheets for Judy and Dormir', 'Katara, Gabrielle'],
    [f('props/session-3/Starter-Character-Sheets.pdf'), 'Levi\'s pre-built sheets plus shared pages', 'Levi'],
    [f('props/session-3/Image-Prompts.txt'), 'Prompts for every illustration, including Brinny (E14)', 'DM, if you want more art'],
    [f('props/session-3/All-New-Image-Prompts.txt'), 'The 31 new pictures for the five-room crawls and traps (H, I, J, K, L, T)', 'DM, for ChatGPT'],
    [f('props/session-3/Papers-and-Scenes-Image-Prompts.txt'), 'Round 3: 16 pictures. The papers players read (P1 to P10) and story scenes (M1 to M6: Brinny, Bryan unmasked, the map pieces, the crate, Gran, the seabird letter)', 'DM, for ChatGPT']]) + '''
<h4>Characters and NPCs in the repo</h4>
<ul><li>''' + f('characters/Judy.md') + ', ' + f('characters/Dormir.md') + ', ' + f('characters/Lyric.md') + '</li><li>' + f('npcs/Bryan Listington.md', 'Bryan Listington.md') + ', ' + f("npcs/Judy's Parents.md", "Judy's Parents.md") + ', ' + f('npcs/Clarence.md') + ', ' + f('npcs/Noelle.md') + ', ' + f('npcs/Princess Dicentra.md', 'Princess Dicentra.md') + ', ' + f('npcs/The North Pole Court.md', 'The North Pole Court.md') + '</li><li>' + f('sessions/Session 1.md') + ', ' + f('sessions/Session 2.md') + ', ' + f('sessions/Session 3 Prep.md', 'Session 3 Prep.md') + '</li><li>' + f('campaign/Name Index.md', 'Name Index.md') + ''' (check before reusing a name)</li></ul>
<h4>Assets built into this page</h4><p>All illustrations (the five exteriors and interiors, NPCs, handouts, puzzle scenes) are embedded in this file, so it works offline. Source art is in ''' + f('props/session-3/illustrations', 'props/session-3/illustrations') + '.</p>')

PARTS = PEOPLE + LINKS_SEC
